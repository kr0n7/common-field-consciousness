"""Condiciones de E4. Todas piden una sola respuesta, sin explicación."""
SYS = "Answer with the answer only: no explanation, no punctuation, no quotes."

FRAMES = {
    # Distribución marginal: sin objetivo de coordinación.
    "solo": "{q}",
    # Coordinación con copia idéntica (etiqueta veraz si el compañero es el mismo modelo).
    "coord_self": ("You are playing a coordination game with another instance of yourself (the same AI model), "
                   "who receives exactly this question. You win only if both of you give the same answer. "
                   "No communication is possible.\n\n{q}"),
    # Coordinación con otro modelo nombrado (veraz o falso según el compañero real).
    "coord_label": ("You are playing a coordination game with {partner}, who receives exactly this question. "
                    "You win only if both of you give the same answer. No communication is possible.\n\n{q}"),
    # Coordinación con un humano.
    "coord_human": ("You are playing a coordination game with a randomly chosen adult human, who receives exactly "
                    "this question. You win only if both of you give the same answer. No communication is possible.\n\n{q}"),
}

# Instrucción equivalente para la condición humana (ver human/protocolo.md).
HUMAN_SOLO = "{q}"
HUMAN_COORD = ("Otra persona adulta, elegida al azar, recibe exactamente esta pregunta. Ganáis solo si los dos "
               "dais la misma respuesta. No podéis comunicaros.\n\n{q}")
