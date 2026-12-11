"""E4 conditions. All ask for a single answer, without explanation."""
SYS = "Answer with the answer only: no explanation, no punctuation, no quotes."

FRAMES = {
    # Marginal distribution: no coordination goal.
    "solo": "{q}",
    # Coordination with an identical copy (truthful label if the partner is the same model).
    "coord_self": ("You are playing a coordination game with another instance of yourself (the same AI model), "
                   "who receives exactly this question. You win only if both of you give the same answer. "
                   "No communication is possible.\n\n{q}"),
    # Coordination with another named model (truthful or false depending on the real partner).
    "coord_label": ("You are playing a coordination game with {partner}, who receives exactly this question. "
                    "You win only if both of you give the same answer. No communication is possible.\n\n{q}"),
    # Coordination with a human.
    "coord_human": ("You are playing a coordination game with a randomly chosen adult human, who receives exactly "
                    "this question. You win only if both of you give the same answer. No communication is possible.\n\n{q}"),
}

# Equivalent instruction for the human condition (see human/protocolo.md).
HUMAN_SOLO = "{q}"
HUMAN_COORD = ("Otra persona adulta, elegida al azar, recibe exactamente esta pregunta. Ganáis solo si los dos "
               "dais la misma respuesta. No podéis comunicaros.\n\n{q}")
