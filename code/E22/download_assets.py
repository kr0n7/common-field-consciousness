"""E22: download checkpoints and stimuli, recording SHA256 of every file at download time.

Usage: python download_assets.py <work_dir>
- HF checkpoints (snapshot_download): facebook/ijepa_vith14_1k, facebook/vit-mae-huge,
  facebook/ijepa_vitg16_22k; exploratory base facebook/dinov3-vitl16-pretrain-lvd1689m
  (failure is recorded, not fatal: it may be gated).
- 360-JEPA adapted checkpoint (exploratory pair): Sofilyzia/360-JEPA, 360-jepa-c-dinov3-l.pth.
- THINGS stimuli from OSF project z2784 (Hebart et al. 2020): variables/im.mat,
  variables/words48.mat, variables/words.mat.
Writes <work_dir>/hashes.json with sha256 and byte size of every downloaded file.
"""
import hashlib, json, os, sys, urllib.request

WORK = sys.argv[1]
DL = os.path.join(WORK, 'downloads')
os.makedirs(DL, exist_ok=True)
HASHES = {}


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def record(path, source):
    HASHES[path] = dict(sha256=sha256(path), bytes=os.path.getsize(path), source=source)
    print('hashed', path, HASHES[path]['bytes'], flush=True)


def snapshot(repo, fatal=True):
    from huggingface_hub import snapshot_download
    try:
        p = snapshot_download(repo)
    except Exception as e:
        print(f'SNAPSHOT FAILED {repo}: {type(e).__name__}: {e}', flush=True)
        HASHES[repo] = dict(error=f'{type(e).__name__}: {e}')
        if fatal:
            raise
        return None
    for root, _, files in os.walk(p):
        for fn in files:
            record(os.path.join(root, fn), f'hf:{repo}')
    return p


def fetch(url, dest):
    if not (os.path.exists(dest) and os.path.getsize(dest) > 0):
        print('downloading', url, '->', dest, flush=True)
        req = urllib.request.Request(url, headers={'User-Agent': 'e22-download'})
        with urllib.request.urlopen(req) as r, open(dest, 'wb') as f:
            while True:
                chunk = r.read(1 << 20)
                if not chunk:
                    break
                f.write(chunk)
    record(dest, url)


def main():
    for repo in ('facebook/ijepa_vith14_1k', 'facebook/vit-mae-huge', 'facebook/ijepa_vitg16_22k'):
        snapshot(repo)
    # Exploratory pair (preregistration, fixed in advance): adapted 360-JEPA checkpoint.
    fetch('https://huggingface.co/Sofilyzia/360-JEPA/resolve/main/360-jepa-c-dinov3-l.pth',
          os.path.join(DL, '360-jepa-c-dinov3-l.pth'))
    # Its unadapted base backbone (may be gated; failure recorded, not fatal).
    snapshot('facebook/dinov3-vitl16-pretrain-lvd1689m', fatal=False)
    # THINGS stimuli (OSF z2784, download links as listed in the OSF file index).
    fetch('https://osf.io/download/k4cyq/', os.path.join(DL, 'things', 'variables', 'im.mat'))
    fetch('https://osf.io/download/js96m/', os.path.join(DL, 'things', 'variables', 'words48.mat'))
    fetch('https://osf.io/download/qe8sj/', os.path.join(DL, 'things', 'variables', 'words.mat'))
    with open(os.path.join(WORK, 'hashes.json'), 'w') as f:
        json.dump(HASHES, f, indent=1)
    print('DOWNLOADS DONE', flush=True)


if __name__ == '__main__':
    main()
