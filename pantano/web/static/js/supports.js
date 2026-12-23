/** Apoyos de una sola cara. Los islotes frágiles avisan antes de hundirse. */
export function settle(run, dt, dashing) {
    const { rules, player: p, pads } = run;
    let nextY = p.y + (dashing ? p.vy * dt : run.motion.dy);
    let landing = -1;
    for (const [i, pad] of pads.entries()) {
        const above = p.y <= pad.y;
        pad.y = pad.base + pad.lift * Math.sin(run.elapsed * 2);
        if (pad.fragile) {
            if (run.elapsed >= pad.returnAt) pad.sinkAt = pad.returnAt = Infinity;
            pad.hidden = run.elapsed >= pad.sinkAt;
            if (pad.hidden) continue;
        }
        if (Math.abs(p.x - pad.center) > pad.w / 2 + 8) continue;
        if (run.ground === i || (above && p.vy >= 0 && nextY >= pad.y)) {
            nextY = pad.y;
            landing = i;
            p.vy = 0;
            run.grace = rules.grace;
            if (pad.fragile && !Number.isFinite(pad.sinkAt)) {
                pad.delay = rules.sinkAfter;
                pad.sinkAt = run.elapsed + rules.sinkAfter;
                pad.returnAt = pad.sinkAt + rules.resurface;
            }
        }
    }
    p.y = nextY;
    if (dashing) p.vy = 0;
    if (landing >= 0) run.motion.support(run.ground < 0);
    run.ground = landing;
}

export function preparePads(level) {
    return level.pads.map(([x, y, w, lift = 0], i) => ({
        x, y, w, lift, base: y, center: x + w / 2,
        fragile: level.fragile.includes(i), sinkAt: Infinity, returnAt: Infinity,
    }));
}
