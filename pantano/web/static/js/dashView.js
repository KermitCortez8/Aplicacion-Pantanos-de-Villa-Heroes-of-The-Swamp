import { drawAim } from '#game/aim';
import { byId } from '#game/view';

const reduced = matchMedia('(prefers-reduced-motion: reduce)');

export function dashDisplay(run) {
    const { dash } = run;
    if (!dash) return;
    const state = dash.active ? 'active' : dash.ready ? 'ready' : 'spent';
    if (document.body.dataset.dash !== state) {
        document.body.dataset.dash = state;
        const description = state === 'ready' ? 'Dash disponible' : 'Dash en recarga';
        for (const button of document.querySelectorAll('[data-pad="dash"]')) {
            button.setAttribute('aria-label', description + '. Desliza para apuntar.');
        }
    }
    const fraction = dash.needsGround && !dash.active ? 0 : 1 - dash.cooldown / dash.delay;
    byId('dash-meter').style.transform = 'scaleX(' + Math.max(0, fraction) + ')';
}

export function dashTrail(ctx, run, x, y) {
    const { dash } = run;
    drawAim(ctx, run, x, y);
    if (!dash?.active || reduced.matches) return;
    const distance = Math.min(128, (dash.config.duration - dash.active) * dash.config.speed);
    ctx.save();
    ctx.translate(x, y);
    ctx.rotate(Math.atan2(dash.y, dash.x));
    for (let i = -2; i <= 2; i++) {
        const length = distance * (1 - Math.abs(i) * .21);
        ctx.fillStyle = i === 0 ? '#fffbea' : Math.abs(i) === 1 ? '#90fff2' : '#4dbfff';
        ctx.fillRect(-length - 10, i * 8, length, 5);
        ctx.fillRect(-length - 22, i * 8, 6, 4);
    }
    ctx.lineWidth = 3;
    ctx.strokeStyle = '#b4fff5';
    ctx.beginPath();
    ctx.arc(0, 0, 40, -1.1, 1.1);
    ctx.stroke();
    ctx.restore();
}

export function drawFragile(ctx, pad, elapsed) {
    const active = Number.isFinite(pad.sinkAt);
    const y = pad.y + 1;
    if (pad.hidden) {
        ctx.fillStyle = '#ffddab95';
        for (let x = pad.x + 3; x < pad.x + pad.w - 6; x += 16) ctx.fillRect(x, y, 8, 3);
        return;
    }
    ctx.fillStyle = active ? '#ff513d' : '#ff9734';
    ctx.fillRect(pad.x + 3, y, pad.w - 6, 7);
    ctx.fillStyle = '#612641';
    for (let x = pad.x + 7; x < pad.x + pad.w - 8; x += 15) ctx.fillRect(x, y, 6, 7);
    if (active) {
        ctx.fillStyle = '#fff4a2';
        ctx.fillRect(pad.x, y - 5, pad.w * Math.min(1, (pad.sinkAt - elapsed) / pad.delay), 4);
    }
}
