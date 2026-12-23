import { Effects } from '#game/effects';
import { Dash } from '#game/dash';
import { advanceHazards, clamp, createHazard } from '#game/hazards';

// World units are independent of the pixel density and refresh rate of the screen.
export function worldSize(width, height, shortSide) {
    const scale = shortSide / Math.min(width, height);
    return { width: width * scale, height: height * scale };
}

export class Flight {
    constructor(rules, size, random = Math.random) {
        this.rules = rules;
        this.dash = new Dash(rules.dash);
        this.size = size;
        this.random = random;
        this.player = { x: size.width / 2, y: size.height / 2, facing: 1 };
        this.hazards = [];
        this.fx = new Effects();
        this.elapsed = 0;
        this.nextSpawn = 0;
        this.over = false;
        this.unlocked = rules.hazards.filter(type => type.at === 0).length;
    }

    resize(size) {
        for (const item of [this.player, ...this.hazards]) {
            item.x *= size.width / this.size.width;
            item.y *= size.height / this.size.height;
        }
        this.size = size;
        this.move(0, 0, 0);
    }

    move(dx, dy, seconds, speed = this.rules.speed) {
        const bird = this.player;
        const distance = Math.max(1, Math.hypot(dx, dy));
        const step = speed * seconds / distance;
        const margin = this.rules.birdSize * 0.5;
        bird.x = clamp(bird.x + dx * step, margin, this.size.width - margin);
        bird.y = clamp(bird.y + dy * step, margin, this.size.height - margin);
        if (Math.abs(dx) > 0.03) bird.facing = Math.sign(dx);
    }

    spawn() {
        const { rampSeconds, spawnInterval, minInterval } = this.rules;
        const difficulty = Math.min(1, this.elapsed / rampSeconds);
        const interval = spawnInterval + (minInterval - spawnInterval) * difficulty;
        this.nextSpawn += interval;
        if (this.hazards.length >= this.rules.maxHazards) return;

        // Estrenar el siguiente objeto en un turno normal evita apariciones dobles.
        const types = this.rules.hazards;
        const next = types[this.unlocked];
        let type;
        if (next && this.elapsed >= next.at) {
            type = next;
            this.unlocked++;
        } else {
            type = types[Math.floor(this.random() * this.unlocked)];
        }
        this.hazards.push(createHazard(
            this.rules, this.size, this.player, difficulty, this.random, type
        ));
    }

    steer(input, dt) {
        if (!input.target) return this.move(input.dx ?? 0, input.dy ?? 0, dt);
        const step = dt * this.rules.speed;
        const dx = (input.target.x - this.player.x) / step;
        const dy = (input.target.y - this.player.y) / step;
        this.move(dx, dy, dt);
    }

    update(seconds, input) {
        if (input.dash && !this.over) {
            const p = this.player;
            const dx = input.target ? input.target.x - p.x : input.dx;
            const dy = input.target ? input.target.y - p.y : input.dy;
            this.dash.request(input.aim?.x ?? dx ?? 0, input.aim?.y ?? dy ?? 0, p.facing);
        }
        // Acotar el paso evita que un residuo atraviese al ave entre dos comprobaciones.
        while (seconds > 1e-9 && !this.over) {
            this.dash.launch(this);
            const dt = Math.min(1 / 120, seconds, this.dash.cooldown || Infinity);
            seconds -= dt;
            this.elapsed += dt;
            const dashTime = this.dash.tick(dt);
            if (dashTime) this.move(this.dash.x, this.dash.y, dashTime, this.rules.dash.speed);
            if (dt > dashTime) this.steer(input, dt - dashTime);
            if (this.elapsed >= this.nextSpawn) this.spawn();
            this.over = advanceHazards(this, dt);
        }
    }
}
