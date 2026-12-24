"""E22 fixup: download THINGS stimuli (dirs were missing), try the MTPano pair for the
exploratory 360-JEPA addition (the DINOv3 base is gated, 401), and (re)compute SHA256
for every downloaded file into hashes.json. The HF checkpoints and the 360-JEPA adapted
checkpoint were downloaded minutes earlier and have not been used yet; their hashes are
computed now, before any model is loaded, and the timing is declared in the README."""
import hashlib, json, os, sys, urllib.request

WORK = sys.argv[1]
DL = os.path.join(WORK, 'downloads')
os.makedirs(os.path.join(DL, 'things', 'variables'), exist_ok=True)
HASHES = {}


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def record(path, source):
    HASHES[path] = dict(sha256=sha256(path), bytes=os.path.getsize(path), source=source)
    print('hashed', os.path.basename(path), HASHES[path]['bytes'], flush=True)


def fetch(url, dest):
    if not (os.path.exists(dest) and os.path.getsize(dest) > 0):
        print('downloading', url, flush=True)
        req = urllib.request.Request(url, headers={'User-Agent': 'e22-download'})
        with urllib.request.urlopen(req) as r, open(dest, 'wb') as f:
            while True:
                chunk = r.read(1 << 20)
                if not chunk:
                    break
                f.write(chunk)
    record(dest, url)


def snapshot(repo):
    from huggingface_hub import snapshot_download
    try:
        p = snapshot_download(repo)
    except Exception as e:
        print(f'SNAPSHOT FAILED {repo}: {type(e).__name__}: {e}', flush=True)
        HASHES[repo] = dict(error=f'{type(e).__name__}: {e}')
        return None
    for root, _, files in os.walk(p):
        for fn in files:
            record(os.path.join(root, fn), f'hf:{repo}')
    return p


def main():
    var = os.path.join(DL, 'things', 'variables')
    fetch('https://osf.io/download/k4cyq/', os.path.join(var, 'im.mat'))
    fetch('https://osf.io/download/js96m/', os.path.join(var, 'words48.mat'))
    fetch('https://osf.io/download/qe8sj/', os.path.join(var, 'words.mat'))
    # Re-hash the checkpoints downloaded by download_assets.py (unused so far).
    from huggingface_hub import snapshot_download
    for repo in ('facebook/ijepa_vith14_1k', 'facebook/vit-mae-huge', 'facebook/ijepa_vitg16_22k'):
        p = snapshot_download(repo)
        for root, _, files in os.walk(p):
            for fn in files:
                record(os.path.join(root, fn), f'hf:{repo}')
    record(os.path.join(DL, '360-jepa-c-dinov3-l.pth'), 'hf:Sofilyzia/360-JEPA')
    HASHES['facebook/dinov3-vitl16-pretrain-lvd1689m'] = dict(
        error='GatedRepoError: 401 Client Error (recorded at download attempt, download_assets.py)')
    # Alternative exploratory pair: MTPano-adapted checkpoint + its public base.
    fetch('https://huggingface.co/Sofilyzia/360-JEPA/resolve/main/360-jepa-c-mtpano-140k.pth',
          os.path.join(DL, '360-jepa-c-mtpano-140k.pth'))
    snapshot('jdzhang0929/MTPano')
    with open(os.path.join(WORK, 'hashes.json'), 'w') as f:
        json.dump(HASHES, f, indent=1)
    print('FIXUP DONE', flush=True)


if __name__ == '__main__':
    main()
