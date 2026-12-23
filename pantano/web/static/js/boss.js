// Cada pluma sellada reduce la mancha. El ataque se anuncia antes del impacto.
export function tide(run) {
    const boss = run.level.boss;
    if (!boss || run.player.x < run.pads[boss.start].x) return null;
    const left = boss.seals.filter(i => run.remaining.has(i)).length;
    if (!left) return null;
    const phase = boss.seals.length - left;
    const period = 3.1 - phase * .45;
    const jets = boss.jets.map((index, j) => {
        const pad = run.pads[index], next = run.pads[index + 1];
        const x = (pad.x + pad.w + next.x) / 2;
        const top = Math.max(pad.y, next.y) - 60 - phase * 12;
        const time = Math.max(0, run.elapsed - run.waveStart - j * .35) % period;
        const rise = Math.max(0, Math.min(1, (time - 1) * 5, (1.72 - time) * 5));
        const y = run.rules.water - (run.rules.water - top) * rise;
        return { x, y, top, warning: time < 1, active: rise > 0 };
    });
    return { left, phase, jets };
}

export function updateTide(run) {
    const boss = run.level.boss;
    if (!boss || run.player.x < run.pads[boss.start].x) {
        run.waveStart = null;
        run.tide = null;
        return false;
    }
    run.waveStart ??= run.elapsed;
    run.tide = tide(run);
    return run.tide?.jets.some(j => j.active &&
        Math.abs(run.player.x - j.x) < 28 && run.player.y - 6 > j.y);
}
