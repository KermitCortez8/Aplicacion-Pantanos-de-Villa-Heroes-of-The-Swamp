const sprites = { bag: 'bolsa', bottle: 'botella', cloud: 'nube', net: 'red' };

export function drawThreats(ctx, run, art, left, width) {
    for (const item of run.route.threats) {
        if (item.spent || item.x < left - 55 || item.x > left + width + 55) continue;
        ctx.save();
        ctx.translate(item.x, item.y);
        if (item.kind === 'bottle') ctx.rotate(3 * Math.sin(run.elapsed * 2.3 + item.i));
        if (item.kind === 'bag') ctx.rotate(.25 * Math.sin(run.elapsed * 3));
        const w = item.kind === 'cloud' ? 100 : 62;
        ctx.drawImage(art[sprites[item.kind]], -w / 2, -31, w, 62);
        ctx.restore();
    }
    const { x, y } = run.player;
    if (run.route.trap) ctx.drawImage(art.red, x - 44, y - 72, 88, 80);
    if (run.route.slow) {
        ctx.fillStyle = '#b6fa68';
        for (let i = 0; i < 5; i++) {
            ctx.fillRect(x + 40 * Math.cos(i * 3 + run.elapsed * 4), y - i * 12, 5, 5);
        }
    }
}

export function drawBoss(ctx, run, art, left, width) {
    if (!run.tide) return;
    const water = run.rules.water;
    const { jets, phase } = run.tide;
    const x = left + width * .8;
    const y = water - 133 + Math.sin(run.elapsed * 3) * 5 + phase * 5;
    ctx.drawImage(art.derrame, x - 108, y, 216, 144);
    for (let i = 0; i < 3; i++) {
        ctx.fillStyle = '#1b132d';
        ctx.fillRect(x - 52 + i * 36, y - 4, 34, 11);
        ctx.fillStyle = i < 3 - phase ? '#ff6941' : '#3e3457';
        ctx.fillRect(x - 50 + i * 36, y - 2, 30, 7);
    }
    for (const jet of jets) {
        if (jet.warning) {
            ctx.fillStyle = '#ffcb68';
            for (let h = jet.top; h < water; h += 15) ctx.fillRect(jet.x - 2, h, 4, 7);
            ctx.fillRect(jet.x - 18, water - 5, 36, 5);
        }
        if (!jet.active) continue;
        ctx.fillStyle = '#201530';
        ctx.fillRect(jet.x - 16, jet.y, 32, water - jet.y);
        ctx.fillStyle = '#784698';
        ctx.fillRect(jet.x - 11, jet.y, 8, water - jet.y);
        ctx.drawImage(art.aceite, jet.x - 23, jet.y - 15, 46, 46);
    }
}
