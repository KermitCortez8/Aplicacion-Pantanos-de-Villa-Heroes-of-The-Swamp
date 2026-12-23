"""Chorros de petróleo que se anuncian antes de emerger del agua."""

from dataclasses import dataclass

from .world import RULES

WATER = RULES["platforms"]["water"]


@dataclass
class Jet:
    x: float
    y: float
    top: float
    warning: bool


@dataclass
class Tide:
    left: int
    phase: int
    jets: list


def update_tide(run):
    boss = run.level.get("boss")
    if not boss or run.x < run.pads[boss["start"]][0]:
        run.wave_start = run.tide = None
        return False
    if run.wave_start is None:
        run.wave_start = run.elapsed
    left = len(run.remaining.intersection(boss["seals"]))
    if not left:
        run.tide = None
        return False
    phase = len(boss["seals"]) - left
    period = 3.1 - phase * .45
    jets = []
    for j, i in enumerate(boss["jets"]):
        pad, next_pad = run.pads[i:i + 2]
        x = (pad[0] + pad[2] + next_pad[0]) / 2
        top = max(pad[1], next_pad[1]) - 60 - phase * 12
        time = max(0, run.elapsed - run.wave_start - j * .35) % period
        rise = max(0, min(1, (time - 1) * 5, (1.72 - time) * 5))
        jets.append(Jet(x, WATER - (WATER - top) * rise, top, time < 1))
    run.tide = Tide(left, phase, jets)
    return any(j.y < WATER and abs(run.x - j.x) < 28 and run.y - 6 > j.y for j in jets)
