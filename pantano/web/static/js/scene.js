import { particles } from '#game/particles';
import { scenery } from '#game/scenery';
import { dashDisplay, dashTrail } from '#game/dashView';
import { drawPlatforms } from '#game/platformScene';
import { worldSize } from '#game/flight';

// The three columns of aves.png share two frames. Anchor at each bird's body.
const FRAME = 512;
const CENTERS = [273, 760, 1270];

export function portraits(atlas) {
    for (const canvas of document.querySelectorAll('.portrait')) {
        const ctx = canvas.getContext('2d');
        ctx.imageSmoothingQuality = 'high';
        ctx.drawImage(atlas, CENTERS[canvas.dataset.bird] - 253, 30, 506, 443, 0, 0, 256, 224);
    }
}

function warning(ctx, item, { width, height }) {
    const x = Math.max(22, Math.min(width - 22, item.x));
    const y = Math.max(22, Math.min(height - 22, item.y));
    ctx.save();
    ctx.translate(x, y);
    ctx.rotate(item.edge * Math.PI / 2);
    const scale = 1 + 0.1 * Math.sin(item.warning * 18);
    ctx.scale(scale, scale);
    ctx.beginPath();
    ctx.moveTo(-14, -8);
    ctx.lineTo(14, -8);
    ctx.lineTo(0, 11);
    ctx.closePath();
    ctx.lineWidth = 7;
    ctx.strokeStyle = '#421832';
    ctx.stroke();
    ctx.lineWidth = 3;
    ctx.strokeStyle = '#fff2b4';
    ctx.stroke();
    ctx.fillStyle = '#ff4130';
    ctx.fill();
    ctx.restore();
}

export class Scene {
    constructor(canvas, images) {
        this.canvas = canvas;
        this.ctx = canvas.getContext('2d');
        this.images = images;
    }

    fit(shortSide) {
        const header = document.querySelector('header').getBoundingClientRect();
        const top = Math.ceil(header.bottom + 12);
        const size = worldSize(innerWidth, Math.max(1, innerHeight - top), shortSide);
        this.resize(size, top);
        return size;
    }

    resize({ width, height }, top) {
        this.canvas.style.top = top + 'px';
        this.canvas.style.height = (window.innerHeight - top) + 'px';
        const ratio = Math.min(2, window.devicePixelRatio);
        this.canvas.width = Math.round(window.innerWidth * ratio);
        this.canvas.height = Math.round((window.innerHeight - top) * ratio);
        this.ctx.setTransform(this.canvas.width / width, 0, 0, this.canvas.height / height, 0, 0);
        this.ctx.imageSmoothingQuality = 'high';
    }

    draw(flight, bird, showBird = true) {
        const { ctx, images } = this;
        const { player, elapsed, hazards, size, rules } = flight;
        ctx.clearRect(0, 0, size.width, size.height);
        dashDisplay(flight);
        if (flight.pads) return drawPlatforms(ctx, flight, images, bird);
        scenery(ctx, images, 0, size.width, size.height, elapsed);
        for (const item of hazards) {
            if (item.warning > 0) {
                warning(ctx, item, size);
                continue;
            }
            const r = item.size / 2;
            ctx.save();
            ctx.translate(item.x, item.y);
            ctx.rotate(item.spin ? elapsed * item.spin : Math.sin(elapsed * 4) * 0.23);
            ctx.drawImage(images[item.kind], -r, -r, r * 2, r * 2);
            ctx.restore();
        }
        if (!showBird) return;
        particles(ctx, flight, images);
        dashTrail(ctx, flight, player.x, player.y);
        ctx.save();
        ctx.translate(player.x, player.y);
        ctx.scale(player.facing, 1);
        const frame = Math.floor(elapsed * 5) % 2;
        const side = rules.birdSize;
        ctx.drawImage(images.atlas, bird * FRAME, frame * FRAME, FRAME, FRAME,
            -side / 2, -side * (frame ? .39 : .57), side, side);
        ctx.restore();
    }
}
