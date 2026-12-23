import { guidance } from '#game/route';
import { byId } from '#game/view';

const touch = matchMedia('(any-pointer: coarse), (max-width: 700px)');

function drawTrail(run) {
    const { width } = run.route;
    const ctx = byId('trail').getContext('2d');
    const span = ctx.canvas.width - 12;
    const x = Math.round(6 + span * run.player.x / width);
    ctx.clearRect(0, 0, ctx.canvas.width, 16);
    ctx.fillStyle = '#927487';
    ctx.fillRect(6, 6, span, 4);
    ctx.fillStyle = '#73dbc0';
    ctx.fillRect(6, 6, x - 6, 4);
    for (const i of run.level.feathers) {
        const mark = Math.round(6 + span * run.pads[i].center / width);
        ctx.fillStyle = run.remaining.has(i) ? '#ffdc53' : '#75d8ba';
        ctx.fillRect(mark - 4, 3, 8, 10);
    }
    ctx.fillStyle = '#fff5d4';
    ctx.fillRect(x - 3, 0, 6, 16);
}

export function renderRoute(run) {
    const hearts = byId('hearts');
    if (hearts.dataset.lives !== String(run.lives)) {
        hearts.dataset.lives = run.lives;
        hearts.setAttribute('aria-label', `Vidas: ${run.lives} de ${run.rules.lives}`);
        for (const [i, heart] of Array.from(hearts.children).entries()) {
            heart.classList.toggle('empty', i >= run.lives);
        }
    }
    const total = run.level.feathers.length;
    const { tip, back, warning } = guidance(run);
    const label = (id, value) => {
        if (byId(id).textContent !== value) byId(id).textContent = value;
    };
    label('route-name', run.level.name);
    label('feathers', (total - run.remaining.size) + '/' + total);
    const touchIntro = touch.matches && run.index === 0 && tip === run.level.intro;
    label('tip', touchIntro ? 'Mantén ▶ y toca Saltar' : tip);
    const arrow = byId('direction');
    arrow.classList.toggle('back', back);
    const destination = run.remaining.size ? 'Pluma' : 'Bandera';
    const message = destination + (back ? ' a la izquierda' : ' a la derecha');
    if (arrow.getAttribute('aria-label') !== message) arrow.setAttribute('aria-label', message);
    byId('tip').classList.toggle('warning', warning);
    drawTrail(run);
}

export function drawEnemies(ctx, run, oil, left, width) {
    for (const enemy of run.route.enemies) {
        if (enemy.x < left - 44 || enemy.x > left + width + 44) continue;
        const x = Math.round(enemy.x), y = Math.round(enemy.y);
        ctx.drawImage(oil, x - 36, y - 38, 72, 72);
        ctx.fillStyle = '#361d3d';
        ctx.beginPath();
        ctx.moveTo(x, y - 40);
        ctx.lineTo(x - 13, y - 54);
        ctx.lineTo(x, y - 68);
        ctx.lineTo(x + 13, y - 54);
        ctx.closePath();
        ctx.fill();
        ctx.lineWidth = 2;
        ctx.strokeStyle = '#ff8053';
        ctx.stroke();
        ctx.fillStyle = '#ffda70';
        ctx.fillRect(x - 2, y - 62, 4, 10);
        ctx.fillRect(x - 2, y - 50, 4, 4);
    }
    if (!run.route.shield) return;
    ctx.beginPath();
    ctx.arc(run.player.x, run.player.y - 32, 49, 0, Math.PI * 2);
    ctx.fillStyle = '#6de1f537';
    ctx.fill();
    ctx.lineWidth = 4;
    ctx.strokeStyle = '#a6fff1';
    ctx.stroke();
}
