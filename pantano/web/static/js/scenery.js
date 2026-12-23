const reduced = matchMedia('(prefers-reduced-motion: reduce)');

export function scenery(ctx, art, left, width, height, time, front = false) {
    const scroll = reduced.matches ? 0 : left;
    function layer(image, w, h, y, shift, alpha) {
        ctx.globalAlpha = alpha;
        const offset = (shift % w + w) % w;
        for (let x = left - offset; x < left + width; x += w) {
            ctx.drawImage(image, Math.floor(x), y, w + 1, h);
        }
    }
    ctx.save();
    if (front) layer(art.juncos, 440, 68, height - 67, scroll * 1.28, .93);
    else {
        layer(art.nubes, 940, 100, height * .14, scroll * .12 + (reduced.matches ? 0 : time * 9), .45);
        layer(art.sierra, 960, 130, height * .51 - 129, scroll * .24, .19);
    }
    ctx.restore();
}
