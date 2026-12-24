"""E22 (E7 amendment 3): feature extraction for I-JEPA / MAE and their random-weight controls.

Readout fixed by the preregistration: final-layer `last_hidden_state`, mean over patch tokens
(the MAE CLS token is excluded so both models are read the same way); each model's own image
processor; MAE run with mask_ratio = 0. Dissimilarity (1 - cosine) is computed in analysis.py.

Usage: python extract_features.py <repo_dir> <work_dir> [--models ijepa_h,mae_h,...] [--layers]
Saves <work_dir>/features/<domain>__<model>.npy (float32 item vectors) and, with --layers,
<work_dir>/features/<domain>__<model>_layers.npy (per-layer patch-mean vectors, H models only)
and <work_dir>/features/<domain>__mae_h_cls.npy (MAE CLS-token readout, exploratory).
"""
import argparse, json, os, sys
import numpy as np
import torch

MODELS = {
    'ijepa_h': ('facebook/ijepa_vith14_1k', 'pretrained'),
    'mae_h': ('facebook/vit-mae-huge', 'pretrained'),
    'vith_random': ('facebook/ijepa_vith14_1k', 'random'),
    'ijepa_g': ('facebook/ijepa_vitg16_22k', 'pretrained'),
    'vitg_random': ('facebook/ijepa_vitg16_22k', 'random'),
}


def patches_from_hexes(hexes, size=224):
    """Same uniform patches as code/E7/controls.py (amendment 1)."""
    from PIL import Image
    return [Image.new('RGB', (size, size), tuple(int(h.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4))) for h in hexes]


def load_object_images(work):
    """THINGS images for the 48 concepts, mapped with the authors' own rule:
    intersect(words48, words, 'stable') over variables/words.mat, first occurrence in im.mat."""
    import scipy.io as sio
    from PIL import Image
    var = os.path.join(work, 'downloads', 'things', 'variables')
    w48 = [str(x[0]) for x in sio.loadmat(os.path.join(var, 'words48.mat'))['words48'].ravel()]
    wall = [str(x[0]) for x in sio.loadmat(os.path.join(var, 'words.mat'))['words'].ravel()]
    im = np.asarray(sio.loadmat(os.path.join(var, 'im.mat'))['im']).ravel()
    imgs, used = [], []
    for w in w48:
        j = wall.index(w)  # first occurrence; words48 order preserved ('stable')
        a = np.asarray(im[j])
        if a.dtype != np.uint8:
            a = np.clip(a, 0, 255).astype(np.uint8)
        imgs.append(Image.fromarray(a).convert('RGB'))
        used.append(w)
    return imgs, used


def patch_slice(model, seq_len):
    """Return the slice of the token axis holding patch tokens.
    If the sequence has one extra token (CLS), it is dropped; the count is checked
    against the config's patch grid so any other layout fails loudly."""
    npatch = (model.config.image_size // model.config.patch_size) ** 2
    if seq_len == npatch:
        return slice(0, seq_len)
    if seq_len == npatch + 1:
        return slice(1, seq_len)
    raise ValueError(f'sequence length {seq_len} does not match patch grid {npatch} (+1 CLS)')


def load_model(mid, repo, kind, device):
    from transformers import AutoConfig, AutoImageProcessor, AutoModel
    proc = AutoImageProcessor.from_pretrained(repo)
    if kind == 'random':
        torch.manual_seed(0)
        model = AutoModel.from_config(AutoConfig.from_pretrained(repo))
    else:
        model = AutoModel.from_pretrained(repo)
    if mid.startswith('mae'):
        model.config.mask_ratio = 0.0  # preregistration: no masking at inference
    return model.eval().to(device), proc


@torch.no_grad()
def run(model, proc, imgs, device, want_layers=False):
    feats, layers, cls = [], [], []
    for s in range(0, len(imgs), 8):
        x = proc(images=imgs[s:s + 8], return_tensors='pt').to(device)
        out = model(**x, output_hidden_states=want_layers)
        hs = out.last_hidden_state
        sl = patch_slice(model, hs.shape[1])
        feats.append(hs[:, sl].mean(1).float().cpu().numpy())
        if want_layers:
            allh = out.hidden_states
            layers.append(np.stack([h[:, sl].mean(1).float().cpu().numpy() for h in allh], axis=1))
            if hs.shape[1] == (model.config.image_size // model.config.patch_size) ** 2 + 1:
                cls.append(hs[:, 0].float().cpu().numpy())
    F = np.concatenate(feats)
    L = np.concatenate(layers, axis=0) if layers else None  # (n_items, n_layers, dim)
    C = np.concatenate(cls) if cls else None
    return F, L, C


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('repo'); ap.add_argument('work')
    ap.add_argument('--models', default=','.join(MODELS))
    ap.add_argument('--layers', action='store_true')
    a = ap.parse_args()
    outdir = os.path.join(a.work, 'features')
    os.makedirs(outdir, exist_ok=True)
    device = 'cuda' if torch.cuda.is_available() else 'cpu'
    print('device', device, flush=True)

    hexes = [l.strip() for l in open(os.path.join(a.repo, 'code', 'E7', 'data', 'colores.txt')) if l.strip()]
    colour_imgs = patches_from_hexes(hexes)
    object_imgs, words_used = load_object_images(a.work)
    json.dump(words_used, open(os.path.join(a.work, 'objects_words48.json'), 'w'), indent=0)
    print('stimuli: colour', len(colour_imgs), 'objects', len(object_imgs), flush=True)
    domains = {'colour': colour_imgs, 'objects': object_imgs}

    for mid in a.models.split(','):
        repo, kind = MODELS[mid]
        for dom, imgs in domains.items():
            dest = os.path.join(outdir, f'{dom}__{mid}.npy')
            if os.path.exists(dest):
                print('skip existing', dest, flush=True)
                continue
            model, proc = load_model(mid, repo, kind, device)
            want = a.layers and mid in ('ijepa_h', 'mae_h')
            F, L, C = run(model, proc, imgs, device, want_layers=want)
            np.save(dest, F.astype(np.float32))
            print(mid, dom, 'features', F.shape, flush=True)
            if L is not None:
                np.save(os.path.join(outdir, f'{dom}__{mid}_layers.npy'), np.transpose(L, (1, 0, 2)).astype(np.float32))
                print(mid, dom, 'layers', np.transpose(L, (1, 0, 2)).shape, flush=True)
            if C is not None:
                np.save(os.path.join(outdir, f'{dom}__mae_h_cls.npy'), C.astype(np.float32))
                print(mid, dom, 'cls saved', C.shape, flush=True)
            del model
            if device == 'cuda':
                torch.cuda.empty_cache()
    print('EXTRACTION DONE', flush=True)


if __name__ == '__main__':
    main()
