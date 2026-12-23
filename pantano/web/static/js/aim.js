import { Dash } from '#game/dash';
import { Movement } from '#game/movement';
import { settle } from '#game/supports';

// Compensa pequeñas desviaciones cerca de los ocho ejes. El resto del círculo es libre.
export function gesture(x, y) {
    const length = Math.hypot(x, y);
    if (length < 9) return null;
    const angle = Math.atan2(y, x);
    const axis = Math.round(angle / (Math.PI / 4)) * Math.PI / 4;
    if (Math.abs(angle - axis) <= Math.PI / 30) {
        return { x: Math.round(Math.cos(axis)), y: Math.round(Math.sin(axis)) };
    }
    return { x: x / length, y: y / length };
}

// La guía simula los apoyos sobre una copia. Los enemigos siguen en movimiento.
export function project(run, vector) {
    const dash = new Dash(run.dash.config, !!run.pads);
    const player = { ...run.player };
    dash.start(vector.x, vector.y, player.facing);
    if (!run.pads) {
        const radius = run.rules.birdSize / 2;
        const distance = dash.active * dash.config.speed;
        const bound = (value, max) => Math.max(radius, Math.min(value, max - radius));
        return { x: bound(player.x + distance * dash.x, run.size.width),
            y: bound(player.y + distance * dash.y, run.size.height) };
    }
    const copy = { ...run, player, motion: new Movement(run.skill), pads: run.pads.map(p => ({ ...p })) };
    while (dash.active > 0) {
        const dt = Math.min(1 / 120, dash.active);
        copy.elapsed += dt;
        dash.platformStep(copy, dt);
        settle(copy, dt, true);
        if (player.y >= run.rules.water) break;
    }
    return { x: player.x, y: player.y - 30 };
}

export function drawAim(ctx, run, x, y) {
    if (!run.preview || !run.dash?.ready || run.route?.trap) return;
    const end = project(run, run.preview);
    const length = Math.hypot(end.x - x, end.y - y);
    if (length < 5) return;
    ctx.save();
    ctx.translate(x, y);
    ctx.rotate(Math.atan2(end.y - y, end.x - x));
    for (let d = 47; d < length - 15; d += 15) {
        ctx.fillStyle = '#16182e';
        ctx.fillRect(d - 1, -4, 9, 8);
        ctx.fillStyle = '#a5ffed';
        ctx.fillRect(d, -2, 7, 4);
    }
    ctx.translate(length, 0);
    ctx.beginPath();
    ctx.arc(0, 0, 12, 0, 2 * Math.PI);
    ctx.fillStyle = '#192038b8';
    ctx.fill();
    ctx.lineWidth = 3;
    ctx.strokeStyle = '#a5ffed';
    ctx.stroke();
    ctx.beginPath();
    ctx.moveTo(-3, -6);
    ctx.lineTo(4, 0);
    ctx.lineTo(-3, 6);
    ctx.stroke();
    ctx.restore();
}
