// Integra cada tramo con aceleración constante, también al cruzar el ápice.
export function vertical(run, dt, dash) {
    const { player: p, rules, motion, skill } = run;
    const edge = rules.apexSpeed;
    let v = p.vy, dy = 0;
    let remaining = dt;
    while (remaining > 1e-10) {
        if (motion.armed && v >= 0) motion.beginGlide(dt - remaining);
        const glide = skill.id === 'glide' && motion.active > 0;
        const limit = dash ? 0 : glide ? skill.fallSpeed : Infinity;
        const slow = motion.arc && v >= -edge && v < edge;
        const gravity = rules.gravity * (slow ? rules.apexGravity : 1);
        const next = v < -edge ? -edge : v < 0 ? 0 : v < edge ? edge : Infinity;
        const stop = Math.min(limit, next);
        if (v >= limit) {
            dy += limit * remaining;
            v = limit;
            break;
        }
        const until = (stop - v) / gravity;
        const span = Math.min(remaining, until);
        dy += (v + gravity * span / 2) * span;
        v = span === until ? stop : v + gravity * span;
        remaining -= span;
    }
    if (p.y + dy <= rules.ceiling && v < 0) {
        v = 0;
        dy = rules.ceiling - p.y;
    }
    p.vy = v;
    return dy;
}
