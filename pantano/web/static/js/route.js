import { obstacles, caution } from '#game/threats';

/** Posiciones del mundo compartidas por colisiones, cámara e indicadores. */
export function createRoute(level, pads) {
    const last = pads.at(-1);
    const enemies = [];
    for (const kind of ['patrols', 'jumpers']) {
        for (const i of level[kind]) {
            const a = pads[i], b = pads[i + 1];
            const origin = (a.x + a.w + b.x) / 2;
            const base = Math.max(a.base, b.base);
            enemies.push({ origin, base, x: origin, y: base, phase: i, jumping: kind === 'jumpers' });
        }
    }
    return { width: last.x + last.w, enemies, shield: 0, reason: '',
        threats: obstacles(level, pads), slow: 0, trap: 0 };
}

export function updateEnemies(run, dt) {
    const { route, elapsed, player, rules } = run;
    route.shield = Math.max(0, route.shield - dt);
    let hit = false;
    for (const enemy of route.enemies) {
        const wave = Math.sin(elapsed * 2.7 + enemy.phase);
        enemy.x = enemy.origin + (enemy.jumping ? 7 : 23) * wave;
        enemy.y = enemy.base + (enemy.jumping
            ? 12 - 88 * Math.max(0, wave) : -22 + 6 * Math.sin(elapsed * 5 + enemy.phase));
        const dx = player.x - enemy.x, dy = player.y - 29 - enemy.y;
        if (dx * dx + dy * dy < rules.hitRadius ** 2) hit = true;
    }
    return hit && route.shield === 0;
}

export function guidance(run) {
    const { player, remaining, route, pads } = run;
    const goal = Math.min(...remaining, pads.length - 1);
    const back = player.x > pads[goal].center + 38 && remaining.size > 0;
    const sign = back ? -1 : 1;
    const enemy = route.enemies.some(e => {
        const gap = (e.x - player.x) * sign;
        return gap > 0 && gap < 230;
    });
    const hazard = caution(run, sign);
    let tip = '';
    if (route.shield > 0) tip = route.reason;
    else if (pads[run.ground]?.fragile) tip = '¡Se hunde! Salta ya';
    else if (run.tide || route.trap || route.slow) tip = hazard;
    else if (pads[run.ground + sign]?.fragile && run.ground >= 0) tip = '¡Cuidado con las franjas!';
    else if (hazard) tip = hazard;
    else if (enemy) tip = 'Salta sobre el aceite';
    else if (back) tip = 'Vuelve por la pluma';
    else if (!remaining.size) tip = '¡A la bandera!';
    else if (run.checkpoint === 0) tip = run.level.intro;
    return { back, tip, warning: !!hazard || enemy || route.shield > 0 };
}

export function cameraLeft(run, width) {
    const extent = run.route.width - width;
    return extent < 0 ? extent / 2 : Math.max(0, Math.min(extent, run.player.x - width * .4));
}
