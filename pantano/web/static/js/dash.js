// Impulso de distancia fija, independiente de la frecuencia de pantalla.
export class Dash {
    constructor(config, platform = false) {
        this.config = config;
        this.delay = platform ? config.platformCooldown : config.flightCooldown;
        this.platform = platform;
        this.active = this.cooldown = 0;
        this.needsGround = false;
        this.x = this.y = 0;
        this.pending = 0;
    }

    get ready() { return !this.needsGround && !this.cooldown; }

    request(dx, dy, facing) {
        this.pending = this.config.buffer;
        this.aim = { dx, dy, facing };
    }

    launch(run) {
        if (!this.pending || !this.ready) return;
        this.pending = 0;
        const { dx, dy, facing } = this.aim;
        const { x, y } = run.player;
        if (this.platform && !dx && ((dy > 0 && run.ground >= 0) ||
            (dy < 0 && y <= run.rules.ceiling))) return;
        this.start(dx, dy, facing);
        run.fx.emit(run, 'dash', x, y - (this.platform ? 29 : 0));
    }

    start(dx, dy, facing) {
        if (!this.ready) return;
        const length = Math.hypot(dx, dy);
        this.x = length ? dx / length : facing;
        this.y = length ? dy / length : 0;
        this.active = this.config.duration;
        this.cooldown = this.delay;
        this.needsGround = this.platform;
    }

    tick(dt, grounded = false) {
        this.pending = Math.max(0, this.pending - dt);
        const span = Math.min(dt, this.active);
        this.active = Math.max(0, this.active - dt);
        this.cooldown = Math.max(0, this.cooldown - dt);
        if (this.active < 1e-9) this.active = 0;
        if (this.cooldown < 1e-9) this.cooldown = 0;
        if (grounded && !this.active) this.needsGround = false;
        return span;
    }

    platformStep(run, dt) {
        const span = this.tick(dt, run.ground >= 0);
        if (!span) return false;
        const p = run.player;
        const distance = this.config.speed * span;
        if (this.x) p.facing = Math.sign(this.x);
        p.x = Math.min(run.route.width - 18, Math.max(18, p.x + distance * this.x));
        if (this.y < 0) run.ground = -1;
        p.vy = Math.max(run.rules.ceiling - p.y, this.y * distance) / dt;
        run.grace = 0;
        run.motion.arc = false;
        return true;
    }
}
