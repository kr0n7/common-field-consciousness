"""Reference matrices per domain (E7 amendment 2). Usage: python refs_dom.py [output_dir=data]
objetos (objects): GloVe and word2vec of the names; olores (odours): Morgan r2 2048-bit Tanimoto;
consonantes (consonants): Hamming over Miller-Nicely features (categorical place); morse: Levenshtein between codes.
"""
import os, sys, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
items = lambda d: json.load(open(f'{HERE}/data/{d}_items.json'))


def lev(a, b):
    p = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        c = [i]
        for j, y in enumerate(b, 1):
            c.append(min(p[j] + 1, c[j - 1] + 1, p[j - 1] + (x != y)))
        p = c
    return p[-1]


def main(out):
    R = {}
    from controls import word_matrix
    names = [x['label'] for x in items('objetos')]
    R['objetos__ref_glove'] = word_matrix(names, 'fse/glove-wiki-gigaword-300', 'glove-wiki-gigaword-300.model')
    R['objetos__ref_word2vec'] = word_matrix(names, 'fse/word2vec-google-news-300', 'word2vec-google-news-300.model')
    from rdkit import Chem, DataStructs
    from rdkit.Chem import rdFingerprintGenerator
    gen = rdFingerprintGenerator.GetMorganGenerator(radius=2, fpSize=2048)
    fps = [gen.GetFingerprint(Chem.MolFromSmiles(x['smiles'])) for x in items('olores')]
    R['olores__ref_morgan'] = np.array([[1 - DataStructs.TanimotoSimilarity(a, b) for b in fps] for a in fps])
    F = np.array([x['rasgos'] for x in items('consonantes')])
    R['consonantes__ref_rasgos'] = (F[:, None, :] != F[None, :, :]).sum(-1).astype(float)
    C = [x['code'] for x in items('morse')]
    R['morse__ref_levenshtein'] = np.array([[lev(a, b) for b in C] for a in C], float)
    os.makedirs(out, exist_ok=True)
    for k, v in R.items():
        np.save(f'{out}/{k}.npy', v); print(k, v.shape)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'data'))
