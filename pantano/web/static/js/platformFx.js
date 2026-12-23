import { byId } from '#game/view';

const reduced = matchMedia('(prefers-reduced-motion: reduce)');

export function renderSkill(run) {
    const { name } = run.skill;
    const { status } = run.motion;
    const badge = byId('skill-name');
    if (badge.dataset.skill !== run.skill.id) {
        badge.dataset.skill = run.skill.id;
        badge.textContent = name;
        byId('skill-pad').textContent = run.dash ? 'Dash' : name;
        byId('skill-badge').querySelector('kbd').textContent = run.skill.key;
    }
    if (document.body.dataset.skill !== status) {
        document.body.dataset.skill = status;
        const text = { armed: 'Planeo al descender', ready: 'Disponible', active: 'En uso', spent: 'Sin carga' };
        byId('skill-state').textContent = text[status];
        const button = byId('skill-pad');
        const fold = run.skill.id === 'glide' && (status === 'active' || status === 'armed');
        if (!run.dash) {
            button.textContent = fold ? 'Bajar' : name;
            button.setAttribute('aria-label', button.textContent + ' · ' + text[status]);
            badge.textContent = fold ? (status === 'armed' ? 'Al caer' : 'Bajar') : name;
        }
    }
}

function shadow(ctx, run) {
    const { x, y } = run.player;
    let surface = Infinity;
    for (const pad of run.pads) {
        if (!pad.hidden && pad.y >= y && Math.abs(x - pad.center) <= pad.w / 2 + 8) {
            surface = Math.min(surface, pad.y);
        }
    }
    if (!Number.isFinite(surface)) return;
    const radius = Math.max(9, 26 - (surface - y) * .07);
    ctx.fillStyle = '#341d3f99';
    ctx.beginPath();
    ctx.ellipse(x, surface + 1, radius, 4, 0, 0, 2 * Math.PI);
    ctx.fill();
}

function streaks(ctx, run, frame, atlas, bird) {
    const { active } = run.motion;
    const progress = 1 - active / run.skill.duration;
    ctx.fillStyle = '#fff7a0';
    if (run.skill.id === 'dash') {
        for (const i of [3, 2, 1]) {
            const distance = Math.min(1, progress * 3) * i * 23;
            ctx.globalAlpha = .48 - i * .11;
            ctx.drawImage(atlas, bird * 512, frame * 512, 512, 512,
                -44 - distance, frame ? -58 : -74, 88, 88);
            ctx.globalAlpha = 1;
            ctx.fillRect(-42 - distance, -11 - i * 11, 25 + i * 4, 3);
        }
    } else if (run.skill.id === 'leap') {
        for (const side of [-1, 1]) {
            ctx.fillRect(side * (18 + progress * 14), -9 + progress * 26, 4, 18);
            ctx.fillRect(side * (8 + progress * 8), 3 + progress * 18, 3, 9);
        }
    } else {
        ctx.fillStyle = '#a3fff0';
        for (let i = 0; i < 3; i++) {
            ctx.fillRect(-53 - (progress * 120 + 8 * i) % 22, -16 - i * 10, 28, 3);
        }
    }
}

export function drawPlayer(ctx, run, atlas, bird) {
    const { player: p, motion } = run;
    const gliding = motion.active && run.skill.id === 'glide';
    const frame = run.ground < 0 && !gliding ? (p.vy < -300 ? 1 : Math.floor(run.elapsed * 6) % 2) : 0;
    shadow(ctx, run);
    ctx.translate(p.x, p.y);
    ctx.scale(p.facing, 1);
    if (!reduced.matches) ctx.rotate(Math.max(-.17, Math.min(.15, p.vy / 3100)));
    if (motion.active && !reduced.matches) streaks(ctx, run, frame, atlas, bird);
    if (motion.landing && !reduced.matches) {
        const spread = 1 - motion.landing / .16;
        ctx.fillStyle = '#fff5a5';
        for (const side of [-1, 1]) {
            ctx.fillRect(side * (20 + spread * 26), -6 - 9 * spread, 5, 4);
            ctx.fillRect(side * (28 + spread * 31), -4 - 4 * spread, 4, 3);
        }
    }
    ctx.drawImage(atlas, bird * 512, frame * 512, 512, 512, -44, frame ? -58 : -74, 88, 88);
}
