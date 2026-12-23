import { drawThreats, drawBoss } from '#game/threatView';
import { scenery } from '#game/scenery';
import { particles, landing, impact } from '#game/particles';
import { dashTrail, drawFragile } from '#game/dashView';
import { drawPlayer, renderSkill } from '#game/platformFx';
import { cameraLeft } from '#game/route';
import { renderRoute, drawEnemies } from '#game/routeView';

const compact = matchMedia('(max-height: 510px) and (any-pointer: coarse), (max-height: 510px) and (max-width: 700px)');

function water(ctx, left, right, y, bottom, time) {
    ctx.fillStyle = 'rgba(23,63,82,.65)';
    ctx.fillRect(left, y, right - left, bottom - y);
    for (let i = -1; i < (right - left) / 58; i++) {
        const x = left + i * 58;
        const dy = Math.round(Math.sin(time * 3 + i) * 3);
        ctx.fillStyle = '#ffc482';
        ctx.fillRect(x, y + dy, 34, 3);
        ctx.fillStyle = '#ee916d';
        ctx.fillRect(x + 34, y + dy + 3, 24, 3);
        ctx.fillStyle = '#81a5af';
        ctx.fillRect(x + 20, y + 17 - dy, 16, 2);
    }
}

export function drawPlatforms(ctx, run, art, bird) {
    const { size, rules, elapsed, pads } = run;
    renderRoute(run);
    renderSkill(run);
    const reserve = compact.matches ? 72 : 0;
    const scale = Math.min(size.height / (rules.height + reserve), size.width / 530);
    const width = size.width / scale;
    const top = (size.height / scale - rules.height - reserve) / 2;
    const left = cameraLeft(run, width);
    ctx.save();
    ctx.scale(scale, scale);
    ctx.translate(-left, top);
    impact(ctx, run);
    scenery(ctx, art, left, width, rules.height, elapsed);
    drawBoss(ctx, run, art, left, width);
    water(ctx, left, left + width, rules.water, rules.height + top + reserve, elapsed);
    const flag = pads.at(-1);
    ctx.drawImage(art.meta, flag.center - 10, flag.y - 116, 76, 116);
    for (const [i, pad] of pads.entries()) {
        if (pad.x + pad.w < left || pad.x > left + width) continue;
        const shake = Number.isFinite(pad.sinkAt) ? Math.sin(elapsed * 55) * 3 : 0;
        ctx.save();
        ctx.translate(0, landing(run, i));
        if (!pad.hidden) ctx.drawImage(art.islote, pad.x + shake, pad.y - 30, pad.w, 88);
        if (pad.fragile) drawFragile(ctx, pad, elapsed);
        ctx.restore();
        if (!run.remaining.has(i)) continue;
        const y = pad.y - 83 + 5 * Math.sin(4 * elapsed + i);
        if (run.level.boss?.seals.includes(i)) {
            ctx.strokeStyle = '#94ffeb';
            ctx.lineWidth = 3;
            ctx.beginPath();
            ctx.arc(pad.center, y + 28, 32, 0, Math.PI * 2);
            ctx.stroke();
        }
        ctx.shadowBlur = 12;
        ctx.shadowColor = '#fff194';
        ctx.drawImage(art.pluma, pad.center - 25, y, 50, 56);
        ctx.shadowBlur = 0;
    }
    drawEnemies(ctx, run, art.aceite, left, width);
    dashTrail(ctx, run, run.player.x, run.player.y - 30);
    ctx.save();
    drawPlayer(ctx, run, art.atlas, bird);
    ctx.restore();
    drawThreats(ctx, run, art, left, width);
    particles(ctx, run, art, left, width);
    scenery(ctx, art, left, width, rules.height + top + reserve, elapsed, true);
    ctx.restore();
}
