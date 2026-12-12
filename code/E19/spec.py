"""E19 fixed specification (preregistro/E19-erowid-phenomenology-mechanism.md): substance classes,
features, prompt and models. Do not edit after coding starts."""
import re

SEED = 19
MAX_WORDS = 900
CAP = 150  # max reports per class (random sample with SEED when a class is larger)

CLASS_RULES = [  # (class, regex on the substance name); first match wins
    ("deliriant", r"^(datura|brugmansi|dimenhydrinate|diphenhydramine|scopolamine|atropa belladonna|belladonna|mandrake|meclizine)"),
    ("kappa", r"^salvia divinorum"),
    ("dissociative", r"^(dxm|ketamine|nitrous oxide|pcp)"),
    ("serotonergic", r"^(lsd|lsa|mushrooms|morning glory|h\.b\. woodrose|large hawaiian woodrose|turbina|2c-|dob|dom|tma-2|mescaline|peyote|cacti|dmt|5-meo-dmt|dpt|dipt|5-meo-dipt|4-acetoxy-dipt|4-ho-dipt|amt|5-meo-amt|det|toad venom|bufotenin|ayahuasca)"),
    ("control", r"^(cocaine|crack cocaine|methamphetamine|amphetamine|caffeine|coffee|guarana|codeine|hydrocodone|oxycodone|heroin|opium|methadone|ghb|gbl|1,4-butanediol|kava kava|valerian|alcohol|alprazolam|zolpidem|ephedrine|tobacco|melatonin|betel nut|sertraline|poppy tea|rohypnol|methcathinone|bzp|yohimbe)"),
]
HALLUCINOGEN_CLASSES = ["serotonergic", "dissociative", "kappa", "deliriant"]


def substance_class(name):
    n = name.strip().lower()
    if "&" in n or "," in n or "?" in n or "sold as" in n:
        return None  # combinations and uncertain identity excluded
    for cls, pat in CLASS_RULES:
        if re.match(pat, n):
            return cls
    return None


FEATURES = {
    "unity": "a feeling of unity or oneness with everything, the universe or other beings",
    "ego_dissolution": "loss or dissolution of the sense of self or ego",
    "obe": "an out-of-body experience: perceiving from outside one's body, or leaving or floating above the body",
    "entities": "encountering beings, entities, presences or intelligences experienced as autonomous",
    "light": "seeing or being drawn into an intense bright or white light",
    "tunnel": "moving through a tunnel, passage or vortex",
    "deceased": "meeting or perceiving deceased people (dead relatives or friends)",
    "death_feeling": "feeling that one was dying, had died, or was dead",
    "noetic": "a sense of insight into ultimate truth or reality, felt as more real than everyday reality",
    "ineffable": "saying the experience could not be described or put into words",
    "terror": "intense fear, terror or a hellish, nightmarish experience",
}
MYSTICAL_CORE = ["unity", "ego_dissolution", "noetic", "ineffable"]
NDE_LIKE = ["obe", "light", "tunnel", "deceased", "death_feeling"]

SYSTEM = "You are a careful research assistant coding first-person experience reports. Answer only with the requested JSON."


def prompt(text):
    words = text.split()
    body = " ".join(words[:MAX_WORDS])
    items = "\n".join(f'- "{k}": 1 if the report describes {v}; otherwise 0.' for k, v in FEATURES.items())
    return (f"Read the experience report below and code whether the writer explicitly describes each feature "
            f"during the experience. Code 1 only if the feature is clearly described; if absent or unclear, code 0.\n"
            f"{items}\n\nReport:\n\"\"\"\n{body}\n\"\"\"\n\nReturn a JSON object with exactly these keys and values 0 or 1.")


SCHEMA = {"type": "object", "properties": {k: {"type": "integer", "enum": [0, 1]} for k in FEATURES},
          "required": list(FEATURES)}

MODELS = {  # primary coder and second (validation) coder; files pinned by repository revision
    "primary": ("Qwen/Qwen2.5-3B-Instruct-GGUF", "qwen2.5-3b-instruct-q4_k_m.gguf", "7dabda4d13d513e3e842b20f0d435c732f172cbe"),
    "second": ("bartowski/Llama-3.2-3B-Instruct-GGUF", "Llama-3.2-3B-Instruct-Q4_K_M.gguf", "5ab33fa94d1d04e903623ae72c95d1696f09f9e8"),
}
N_SECOND = 150
