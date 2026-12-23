export const clamp = (value, min, max) => Math.max(min, Math.min(max, value));

// Solo se sortea la coordenada que recorre el borde elegido.
function edgePosition(edge, low, high, length, radius, random) {
    if (edge === low) return -radius;
    if (edge === high) return length + radius;
    return radius + random() * (length - 2 * radius);
}

export function createHazard(rules, { width, height }, player, difficulty, random, type) {
    const { hazardSize, hazardSpeed, warning } = rules;
    const edge = Math.floor(random() * 4);
    const size = Math.round(hazardSize * type.scale);
    const radius = size / 2;
    // Bordes en sentido horario, empezando por arriba.
    const x = edgePosition(edge, 3, 1, width, radius, random);
    const y = edgePosition(edge, 0, 2, height, radius, random);
    const spread = random() < 0.42 ? 0 : 0.56;
    const tx = clamp(player.x + (random() - 0.5) * width * spread, radius, width - radius);
    const ty = clamp(player.y + (random() - 0.5) * height * spread, radius, height - radius);
    const factor = 1 + difficulty * rules.speedGain + random() * rules.speedVariation;
    const speed = hazardSpeed * factor * type.speed;
    const ratio = speed / Math.hypot(tx - x, ty - y);
    return {
        x, y, size, edge, warning, kind: type.id, spin: type.spin,
        hitRadius: size * type.radius,
        vx: (tx - x) * ratio, vy: (ty - y) * ratio,
    };
}

function outside(item, { width, height }) {
    const r = item.size / 2;
    return item.x < -r || item.x > width + r || item.y < -r || item.y > height + r;
}

// Un aviso todavía no se mueve ni colisiona. El primer impacto termina el paso.
export function advanceHazards({ hazards, size, player, rules }, dt) {
    for (let i = hazards.length - 1; i >= 0; i--) {
        const item = hazards[i];
        if (item.warning > 0) {
            item.warning -= dt;
            continue;
        }
        item.x += item.vx * dt;
        item.y += item.vy * dt;
        if (outside(item, size)) {
            hazards.splice(i, 1);
            continue;
        }
        const distance = Math.hypot(item.x - player.x, item.y - player.y);
        if (distance < rules.birdRadius + item.hitRadius) return true;
    }
    return false;
}
