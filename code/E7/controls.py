"""E7 enmienda 1: matrices de control para separar estructura común de herencia del lenguaje.

Uso: python controls.py data/colores.txt ../../results/E7/controls
Genera <nombre>.npy (disimilitud 93x93) y nombres_xkcd.tsv (hex -> nombre asignado).
- ling__glove / ling__word2vec: hex -> nombre XKCD más cercano en CIELAB -> media de vectores de palabra; 1 - coseno.
- vis__dinov2s / vis__dinov2b (sin lenguaje), vis__resnet50 (etiquetas ImageNet),
  vis__clip (lenguaje), vis__dinov2s_random (pesos aleatorios): parche uniforme 224x224; 1 - coseno.
"""
import os, sys, numpy as np, torch
from colorspace import hex2rgb, rgb2lab

torch.set_num_threads(int(os.environ.get('E7_THREADS', '4')))


def cosdist(X):
    X = np.asarray(X, float)
    X = X / np.linalg.norm(X, axis=1, keepdims=True)
    D = 1 - X @ X.T
    D = (D + D.T) / 2
    np.fill_diagonal(D, 0)
    return np.clip(D, 0, None)


def xkcd_names(hexes):
    from matplotlib.colors import XKCD_COLORS
    names = [k.replace('xkcd:', '') for k in XKCD_COLORS]
    labs = np.array([rgb2lab(hex2rgb(v)) for v in XKCD_COLORS.values()])
    out = []
    for h in hexes:
        d = np.linalg.norm(labs - rgb2lab(hex2rgb(h)), axis=1)
        out.append(names[int(np.argmin(d))])
    return out


def word_matrix(names, repo, fname):
    from huggingface_hub import snapshot_download
    from gensim.models import KeyedVectors
    path = snapshot_download(repo)
    kv = KeyedVectors.load(os.path.join(path, fname), mmap='r')
    vecs, oov = [], []
    for n in names:
        ws = [w for w in n.replace('/', ' ').replace("'", ' ').replace('-', ' ').split() if w in kv]
        if not ws:
            ws = [w.capitalize() for w in n.split() if w.capitalize() in kv]
        if not ws:
            oov.append(n); vecs.append(np.zeros(kv.vector_size)); continue
        vecs.append(np.mean([kv[w] for w in ws], 0))
    if oov:
        print(f'{repo}: sin vector para {oov}', flush=True)
    V = np.array(vecs)
    V[np.all(V == 0, 1)] = V[~np.all(V == 0, 1)].mean(0)
    return cosdist(V)


def patches(hexes, size=224):
    from PIL import Image
    return [Image.new('RGB', (size, size), tuple(int(h.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4))) for h in hexes]


@torch.no_grad()
def vision_matrix(kind, imgs):
    from transformers import AutoImageProcessor
    if kind.startswith('dinov2'):
        from transformers import AutoModel, AutoConfig
        repo = 'facebook/dinov2-small' if kind.startswith('dinov2s') else 'facebook/dinov2-base'
        if kind.endswith('random'):
            torch.manual_seed(0)
            model = AutoModel.from_config(AutoConfig.from_pretrained(repo))
        else:
            model = AutoModel.from_pretrained(repo)
        proc = AutoImageProcessor.from_pretrained(repo)
        f = lambda x: model(**x).pooler_output
    elif kind == 'resnet50':
        from transformers import ResNetModel
        repo = 'microsoft/resnet-50'
        model = ResNetModel.from_pretrained(repo); proc = AutoImageProcessor.from_pretrained(repo)
        f = lambda x: model(**x).pooler_output.flatten(1)
    elif kind == 'clip':
        from transformers import CLIPModel, CLIPProcessor
        repo = 'openai/clip-vit-base-patch32'
        model = CLIPModel.from_pretrained(repo); proc = CLIPProcessor.from_pretrained(repo).image_processor
        f = lambda x: model.get_image_features(**x)
    model.eval()
    feats = []
    for s in range(0, len(imgs), 16):
        out = f(proc(images=imgs[s:s + 16], return_tensors='pt'))
        out = out if torch.is_tensor(out) else out.pooler_output
        feats.append(out.float().numpy())
    return cosdist(np.concatenate(feats))


def main(colors, outdir):
    os.makedirs(outdir, exist_ok=True)
    hexes = [l.strip() for l in open(colors) if l.strip()]
    names = xkcd_names(hexes)
    with open(os.path.join(outdir, 'nombres_xkcd.tsv'), 'w') as fh:
        fh.write('hex\tnombre\n' + ''.join(f'{h}\t{n}\n' for h, n in zip(hexes, names)))
    print(f'{len(set(names))} nombres distintos para {len(hexes)} colores', flush=True)
    jobs = {
        'ling__glove': lambda: word_matrix(names, 'fse/glove-wiki-gigaword-300', 'glove-wiki-gigaword-300.model'),
        'ling__word2vec': lambda: word_matrix(names, 'fse/word2vec-google-news-300', 'word2vec-google-news-300.model'),
    }
    imgs = patches(hexes)
    for k in ('dinov2s', 'dinov2b', 'resnet50', 'clip', 'dinov2s_random'):
        jobs['vis__' + k] = (lambda k=k: vision_matrix(k, imgs))
    for name, fn in jobs.items():
        p = os.path.join(outdir, name + '.npy')
        if os.path.exists(p):
            continue
        D = fn()
        np.save(p, D)
        print(name, 'ok', D.shape, flush=True)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
