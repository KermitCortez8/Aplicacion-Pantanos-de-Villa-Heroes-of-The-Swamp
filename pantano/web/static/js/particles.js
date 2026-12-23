const reduced = matchMedia('(prefers-reduced-motion: reduce)');
const colors = {
    gold: ['#fff6ac', '#ffbc35'], jump: ['#fffad5', '#bdf8f7'],
    dash: ['#fffdef', '#8eeeff'], hurt: ['#fffaae', '#ff7945'],
    splash: ['#bbffff', '#53d5fc'], win: ['#ffe568', '#95ffe5'],
};

export function landing(run, i) {
    if (reduced.matches || run.ground !== i) return 0;
    return 5 * Math.sin(Math.PI * run.motion.landing / .16);
}

export function particles(ctx, run, art, left = 0, width = run.size.width) {
    for (const event of run.fx.events) {
        const { kind, x, y } = event;
        const t = run.elapsed - event.time;
        const win = kind === 'win';
        if (t > (win ? 1.1 : .52) || (reduced.matches && t > .14)) continue;
        const water = kind === 'splash';
        ctx.save();
        ctx.globalAlpha = Math.min(1, ((win ? 1.1 : .52) - t) * 4);
        for (let i = 0; i < (win ? 60 : 13); i++) {
            const a = i * 2.4;
            const distance = (reduced.matches ? 17 : 9 + 190 * t) * (.5 + i % 4 / 5);
            let px = x + Math.cos(a) * distance;
            let py = y + Math.sin(a) * distance + 150 * t * t;
            if (water || kind === 'jump') py = y - Math.abs(Math.sin(a)) * distance * 2 + 365*t*t;
            if (win) {
                px = left + width * ((i * 37) % 61) / 61;
                py = 20 + (i % 9) * 24 + 260 * t * t;
            }
            ctx.fillStyle = colors[kind][i % 2];
            if (kind === 'dash' && i % 3 === 0) {
                ctx.drawImage(art.pluma, px - 8, py - 9, 16, 18);
            } else {
                ctx.fillRect(px - 2, py - 3, 4, 8);
                if (kind === 'gold' || win) ctx.fillRect(px - 5, py, 10, 3);
            }
        }
        if (water) {
            ctx.strokeStyle = '#aff7ff';
            ctx.lineWidth = 3;
            ctx.beginPath();
            ctx.ellipse(x, y, 15 + t * 110, 4 + t * 9, 0, 0, Math.PI * 2);
            ctx.stroke();
        }
        ctx.restore();
    }
}

export function impact(ctx, run) {
    if (reduced.matches) return;
    const e = run.fx.events.at(-1);
    if (!e || !['hurt', 'splash'].includes(e.kind)) return;
    const t = run.elapsed - e.time;
    if (t < .18) ctx.translate(5 * (1 - t / .18) * Math.sin(t * 100), 0);
}
