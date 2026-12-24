"""Fill in the per-layer features for ijepa_h (the smoke run had saved its final-layer
features without --layers, and extract_features.py skips existing files)."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import torch
from extract_features import load_model, run, patches_from_hexes, load_object_images

repo, work = sys.argv[1], sys.argv[2]
device = 'cuda' if torch.cuda.is_available() else 'cpu'
hexes = [l.strip() for l in open(os.path.join(repo, 'code', 'E7', 'data', 'colores.txt')) if l.strip()]
domains = {'colour': patches_from_hexes(hexes), 'objects': load_object_images(work)[0]}
model, proc = load_model('ijepa_h', 'facebook/ijepa_vith14_1k', 'pretrained', device)
for dom, imgs in domains.items():
    F, L, C = run(model, proc, imgs, device, want_layers=True)
    dest = os.path.join(work, 'features', f'{dom}__ijepa_h_layers.npy')
    np.save(dest, np.transpose(L, (1, 0, 2)).astype(np.float32))
    print('ijepa_h', dom, 'layers', np.transpose(L, (1, 0, 2)).shape, flush=True)
print('LAYERS DONE', flush=True)
