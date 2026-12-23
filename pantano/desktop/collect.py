"""Plumas, sellos del jefe y banderas de cada recorrido."""

from .boss import update_tide
from .world import RULES

COURSE = RULES["platforms"]


def collect(run):
    for i in run.remaining.copy():
        x, y, width = run.pads[i]
        if abs(run.x - x - width / 2) < 36 and abs(run.y - y + 22) < 48:
            run.remaining.remove(i)
            run.fx.emit(run, "gold", x + width / 2, y - 54)
            if run.tide and i in run.level["boss"]["seals"]:
                run.wave_start = run.elapsed
                update_tide(run)
                if not run.tide:
                    run.fx.emit(run, "win", 0, 0)
    x, _, width = run.pads[-1]
    run.at_flag = run.ground == len(run.pads) - 1 and run.x >= x + width / 2 - 22
    if run.at_flag and not run.remaining:
        if run.index + 1 == len(COURSE["levels"]):
            run.over = True
        else:
            run.enter(run.index + 1)
