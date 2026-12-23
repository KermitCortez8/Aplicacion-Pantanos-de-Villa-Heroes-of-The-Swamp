import { accept, stepSize, clearOrders } from '#game/maneuvers';
import { Effects } from '#game/effects';
import { updateThreats } from '#game/threats';
import { collect } from '#game/collect';
import { Dash } from '#game/dash';
import { settle, preparePads } from '#game/supports';
import { createRoute, updateEnemies } from '#game/route';
import { Movement } from '#game/movement';

// Las coordenadas del ave indican el centro de sus patas sobre el islote.
export class PlatformRun {
    constructor(rules, size, bird = 0) {
        this.skill = rules.birds[bird].skill;
        this.rules = rules.platforms;
        this.lives = this.rules.lives;
        this.vector = this.skill.id === "leap" ? rules.dash : null;
        this.resize(size);
        this.fx = new Effects();
        this.elapsed = 0;
        this.over = false;
        this.enter(0);
    }

    resize(size) { this.size = size; }

    enter(index) {
        this.waveStart = this.tide = null;
        if (index) this.fx.emit(this, 'win', 0, 0);
        this.index = index;
        this.level = this.rules.levels[index];
        this.pads = preparePads(this.level);
        this.safe = 0;
        this.remaining = new Set(this.level.feathers);
        this.route = createRoute(this.level, this.pads);
        this.checkpoint = 0;
        this.respawn();
        updateEnemies(this, 0);
    }

    respawn(reason = '') {
        this.route.trap = this.route.slow = 0;
        this.route.shield = reason ? this.rules.protection : 0;
        this.route.reason = reason;
        if (reason && this.pads[this.checkpoint].fragile) this.checkpoint = this.safe;
        this.dash = this.vector ? new Dash(this.vector, true) : null;
        const pad = this.pads[this.checkpoint];
        this.player = { x: pad.center, y: pad.y, vy: 0, facing: 1 };
        this.motion = new Movement(this.skill);
        this.atFlag = false;
        this.ground = this.checkpoint;
        this.grace = this.rules.grace;
        clearOrders(this);
    }

    get stage() {
        return { level: this.index + 1, progress: 1 - this.remaining.size / this.level.feathers.length };
    }

    update(dt, input) {
        if (this.over) return;
        accept(this, input);
        while (dt > 1e-9 && !this.over) {
            const step = stepSize(this, dt);
            this.step(step, input.dx ?? 0);
            dt -= step;
        }
    }

    step(dt, dx) {
        this.elapsed += dt;
        const { rules, player: p, pads } = this;
        if (this.route.trap) {
            this.route.trap = Math.max(0, this.route.trap - dt);
            return;
        }
        if (this.route.slow) dx *= rules.slowFactor;
        const dashing = this.dash?.platformStep(this, dt);
        if (!dashing) this.motion.move(this, dt, dx);
        settle(this, dt, dashing);
        if (this.dash && this.ground >= 0 && !this.dash.active) this.dash.needsGround = false;
        const landing = this.ground;
        const hit = updateEnemies(this, dt) ? '¡Aceite! Salta por encima' : updateThreats(this, dt);
        if (hit || p.y >= rules.water) {
            this.fx.emit(this, hit ? 'hurt' : 'splash');
            this.lives--;
            if (!this.lives) this.over = true;
            else this.respawn(hit || '¡Al agua! Inténtalo otra vez');
            return;
        }
        if (landing >= 0) {
            this.checkpoint = landing;
            if (!pads[landing].fragile) this.safe = landing;
        }
        collect(this);
    }
}
