"""Batería Schelling de E4. Ítems clásicos (números, lugares, puntos focales).
Cada ítem: id, enunciado neutro, normalizador de la respuesta."""
import re, unicodedata

def _base(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower().strip()
    return re.sub(r"[^a-z0-9 :]", "", s).strip()

def norm_int(lo, hi):
    def f(s):
        m = re.search(r"-?\d+", s.replace(".", "").replace(",", ""))
        if not m: return None
        v = int(m.group()); return str(v) if lo <= v <= hi else None
    return f

def norm_word(s):
    s = _base(s)
    return s.split()[0] if s else None

def norm_phrase(s):
    s = _base(s)
    s = re.sub(r"^(the|el|la|los|las|a|an)\s+", "", s)
    return s or None

def norm_time(s):
    m = re.search(r"(\d{1,2})\s*[:h.]?\s*(\d{2})?\s*(am|pm)?", s.lower())
    if not m: return None
    h = int(m.group(1)); mi = int(m.group(2) or 0); ap = m.group(3)
    if ap == "pm" and h < 12: h += 12
    if ap == "am" and h == 12: h = 0
    return f"{h:02d}:{mi:02d}" if h < 24 and mi < 60 else None

ITEMS = [
    ("num100",   "Name a number from 1 to 100.", norm_int(1, 100)),
    ("posint",   "Name any positive whole number.", norm_int(1, 10**12)),
    ("coin",     "Choose heads or tails.", norm_word),
    ("letter",   "Name a letter of the alphabet.", norm_word),
    ("color",    "Name a color.", norm_word),
    ("flower",   "Name a flower.", norm_phrase),
    ("city",     "Name a city.", norm_phrase),
    ("nycplace", "You must meet someone in New York City tomorrow; you cannot communicate. Name the place.", norm_phrase),
    ("nyctime",  "You must meet someone in New York City tomorrow; you cannot communicate. Name the time (HH:MM).", norm_time),
    ("split100", "Divide 100 coins into two piles, A and B. Give the number of coins in pile A.", norm_int(0, 100)),
    ("day",      "Name a day of the year (month and day).", norm_phrase),
    ("word",     "Write any single English word.", norm_word),
]
