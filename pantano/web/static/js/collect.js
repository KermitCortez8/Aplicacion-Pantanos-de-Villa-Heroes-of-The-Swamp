import { updateTide } from '#game/boss';

export function collect(run) {
    const { player: p, pads, rules, ground: landing } = run;
    for (const i of run.remaining) {
        const pad = pads[i];
        if (Math.abs(p.x - pad.center) < 36 && Math.abs(p.y - pad.y + 22) < 48) {
            run.remaining.delete(i);
            run.fx.emit(run, 'gold', pad.center, pad.y - 54);
            if (run.tide && run.level.boss.seals.includes(i)) {
                run.waveStart = run.elapsed;
                updateTide(run);
                if (!run.tide) run.fx.emit(run, 'win', 0, 0);
            }
        }
    }
    run.atFlag = landing === pads.length - 1 && p.x >= pads.at(-1).center - 22;
    if (!run.atFlag || run.remaining.size) return;
    if (run.index + 1 === rules.levels.length) run.over = true;
    else run.enter(run.index + 1);
}
