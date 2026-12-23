import { clearOrders } from '#game/maneuvers';
import { updateTide } from '#game/boss';

const labels = {
    bag: '¡Bolsa! Salta por encima', bottle: '¡Botella! Salta por encima',
    net: 'Salta sobre la red', cloud: 'Evita la nube verde',
};

export function obstacles(level, pads) {
    const result = [];
    for (const [kind, indices] of Object.entries(level.threats ?? {})) {
        for (const i of indices) {
            const a = pads[i], b = pads[i + 1];
            const origin = (a.x + a.w + b.x) / 2;
            const base = Math.max(a.base, b.base) - 19;
            result.push({ kind, i, origin, base, x: origin, y: base, spent: false });
        }
    }
    return result;
}

function move(item, run, dt) {
    const { i, origin, base, kind } = item;
    const wave = Math.sin(run.elapsed * 2.3 + i);
    if (kind === 'bag') {
        const target = Math.max(origin - 30, Math.min(origin + 30, run.player.x));
        item.x += Math.sign(target - item.x) * Math.min(Math.abs(target - item.x), dt * 62);
        item.y = base - 8 + 13 * wave;
    } else if (kind === 'bottle') {
        const pad = run.pads[i];
        item.x = pad.center + Math.max(44, pad.w / 2 + wave * 12);
        item.y = pad.y - 21;
    } else if (kind === 'cloud') {
        item.x = origin + wave * 34;
        item.y = base - 8 + 10 * wave;
    }
}

export function updateThreats(run, dt) {
    const { route, player, rules } = run;
    route.slow = Math.max(0, route.slow - dt);
    const jet = updateTide(run);
    if (jet && !route.shield) return '¡Petróleo! Salta el chorro';
    for (const item of route.threats) {
        if (item.spent) continue;
        move(item, run, dt);
        const radius = item.kind === 'cloud' ? 47 : 33;
        if (route.shield || Math.hypot(player.x - item.x, player.y - 29 - item.y) >= radius) continue;
        if (item.kind === 'net') {
            clearOrders(run);
            item.spent = true;
            route.trap = rules.trapTime;
        } else if (item.kind === 'cloud') route.slow = rules.slowTime;
        else return labels[item.kind];
    }
    return '';
}

export function caution(run, sign) {
    const { trap, slow, threats } = run.route;
    if (trap) return '¡Enredado! La red se rompe';
    if (slow) return 'Nube · Movimiento lento';
    if (run.tide) return 'La Mancha · ' + run.tide.left + ' / 3 · ¡Salta los chorros!';
    const item = threats.find(t => !t.spent && (t.x - run.player.x) * sign > 0 &&
        Math.abs(t.x - run.player.x) < 245);
    return item ? labels[item.kind] : '';
}
