"""Dimensiones, catálogo de residuos y avance de los niveles."""

from pantano.resources import load_rules

RULES = load_rules()
WIDTH, HEIGHT = 1080, RULES["shortSide"]
TYPES = {item["id"]: item for item in RULES["hazards"]}
STAGES = sorted({item["at"] for item in TYPES.values()})


def clamp(value, low, high):
    return max(low, min(value, high))


def stage_at(seconds):
    level = sum(seconds >= start for start in STAGES)
    start = STAGES[level - 1]
    end = STAGES[level] if level < len(STAGES) else RULES["rampSeconds"]
    progress = (seconds - start) / (end - start) if end > start else 1
    return level, min(1, progress)


def sprite_size(kind):
    return round(RULES["hazardSize"] * TYPES[kind]["scale"])
