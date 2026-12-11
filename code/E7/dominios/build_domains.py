"""E7 enmienda 2: construye matrices humanas de disimilitud para dominios nuevos.

Uso: python build_domains.py <dir_descargas> <dir_salida>
Descargas (ver README): THINGS OSF z2784 (zip), pyrfume dravnieks_1985 (raw GitHub),
CRAN clue/Phonemes.rda y smacof/morse.rda (espejo cran en GitHub).
Salida por dominio: <dom>_humano.npy, <dom>_items.json (etiqueta + texto para el prompt),
y para objetos las dos mitades (<dom>_humano_mitad{0,1}.npy).
"""
import sys, os, re, json, csv, numpy as np


def save(out, dom, D, items, **halves):
    D = np.asarray(D, float); D = (D + D.T) / 2; np.fill_diagonal(D, 0)
    np.save(f'{out}/{dom}_humano.npy', D)
    json.dump(items, open(f'{out}/{dom}_items.json', 'w'), ensure_ascii=False, indent=0)
    for k, H in halves.items():
        H = (H + H.T) / 2; np.fill_diagonal(H, 0); np.save(f'{out}/{dom}_humano_{k}.npy', H)
    print(dom, D.shape, 'rango', D[np.triu_indices(len(D), 1)].min(), D.max())


def objetos(dl, out):
    import scipy.io as sio
    R = sio.loadmat(f'{dl}/things/data/RDM48_triplet.mat')['RDM48_triplet']
    S = sio.loadmat(f'{dl}/things/data/RDM48_triplet_splithalf.mat')
    w = [str(x[0]) for x in sio.loadmat(f'{dl}/things/variables/words48.mat')['words48'].ravel()]
    save(out, 'objetos', R, [dict(label=x, text=x) for x in w],
         mitad0=S['RDM48_triplet_split1'], mitad1=S['RDM48_triplet_split2'])


def olores(dl, out, n=40, seed=0):
    """Dravnieks 1985: perfil de aplicabilidad de 146 descriptores (media de panel); 1 - r de Pearson.
    Solo estímulos a concentración alta; molécula con nombre trivial en pyrfume; muestra de n con semilla."""
    d = f'{dl}/drav'
    mol = {r['CID']: r for r in csv.DictReader(open(f'{d}/molecules.csv'))}
    st = {r['Stimulus']: r for r in csv.DictReader(open(f'{d}/stimuli.csv'))}
    rows = list(csv.reader(open(f'{d}/behavior_1.csv')))
    prof = {}
    for r in rows[1:]:
        s = st[r[0]]
        if s['Conc'] != 'high' or s['CID'] not in mol:
            continue
        m = mol[s['CID']]
        if m['name'].lower() == m['IUPACName'].lower() or re.fullmatch(r'\d+-\d+-\d|schembl\d+', m['name'].lower()):
            continue  # sin nombre trivial (igual a IUPAC o solo CAS)
        prof.setdefault(s['CID'], (m['name'], np.array(r[1:], float)))
    cids = sorted(prof, key=int)
    rng = np.random.default_rng(seed)
    pick = sorted(rng.choice(len(cids), size=min(n, len(cids)), replace=False))
    names = [prof[cids[i]][0] for i in pick]
    X = np.stack([prof[cids[i]][1] for i in pick])
    D = 1 - np.corrcoef(X)
    smiles = [mol[cids[i]]['IsomericSMILES'] for i in pick]
    save(out, 'olores', D, [dict(label=nm, text=nm, cid=cids[i], smiles=sm) for nm, i, sm in zip(names, pick, smiles)])
    print(' disponibles con nombre trivial:', len(cids))


def _rda(path):
    import rdata, warnings
    warnings.filterwarnings('ignore')
    return rdata.read_rda(path)


FON = {  # Miller & Nicely 1955: sílaba, palabra de ejemplo, rasgos (sonora, nasal, fricación, duración, lugar)
    'PA': ('pa', 'pat', 0, 0, 0, 0, 0), 'TA': ('ta', 'top', 0, 0, 0, 0, 1), 'KA': ('ka', 'cat', 0, 0, 0, 0, 2),
    'FA': ('fa', 'fat', 0, 0, 1, 0, 0), 'THETA': ('tha', 'thin', 0, 0, 1, 0, 1), 'SA': ('sa', 'sat', 0, 0, 1, 1, 1),
    'SHA': ('sha', 'shop', 0, 0, 1, 1, 2), 'BA': ('ba', 'bat', 1, 0, 0, 0, 0), 'DA': ('da', 'dog', 1, 0, 0, 0, 1),
    'GA': ('ga', 'gap', 1, 0, 0, 0, 2), 'VA': ('va', 'van', 1, 0, 1, 0, 0), 'THAT': ('dha', 'this', 1, 0, 1, 0, 1),
    'ZA': ('za', 'zoo', 1, 0, 1, 1, 1), 'ZHA': ('zha', 'measure', 1, 0, 1, 1, 2), 'MA': ('ma', 'mat', 1, 1, 0, 0, 0),
    'NA': ('na', 'nap', 1, 1, 0, 0, 1)}


def consonantes(dl, out):
    P = _rda(f'{dl}/cran/Phonemes.rda')['Phonemes']
    labs = [str(x) for x in P.coords['dim_0'].values]
    S = np.asarray(P.values, float)
    off = S[~np.eye(len(S), dtype=bool)]
    D = 1 - S / off.max()
    items = [dict(label=l, text=f'"{FON[l][0]}" (the consonant sound at the start of "{FON[l][1]}")',
                  rasgos=list(FON[l][2:])) for l in labs]
    save(out, 'consonantes', D, items)


MORSE = ['.-', '-...', '-.-.', '-..', '.', '..-.', '--.', '....', '..', '.---', '-.-', '.-..', '--', '-.', '---',
         '.--.', '--.-', '.-.', '...', '-', '..-', '...-', '.--', '-..-', '-.--', '--..', '.----', '..---', '...--',
         '....-', '.....', '-....', '--...', '---..', '----.', '-----']
LET = [chr(65 + i) for i in range(26)] + list('1234567890')


def morse(dl, out):
    from scipy.spatial.distance import squareform
    v = np.asarray(_rda(f'{dl}/cran/morse.rda')['morse'], float)
    D = squareform(v)
    assert D.shape == (36, 36)
    items = [dict(label=l, code=c, text=' '.join('short' if ch == '.' else 'long' for ch in c))
             for l, c in zip(LET, MORSE)]
    save(out, 'morse', D, items)


if __name__ == '__main__':
    dl, out = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True)
    objetos(dl, out); olores(dl, out); consonantes(dl, out); morse(dl, out)
