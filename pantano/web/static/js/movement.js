import { vertical } from '#game/trajectory';

// El movimiento recibe órdenes discretas. Los apoyos y las metas los resuelve PlatformRun.
export class Movement {
    constructor(skill) {
        this.skill = skill;
        this.charged = true;
        this.active = 0;
        this.cooldown = 0;
        this.requested = false;
        this.arc = false;
        this.landing = 0;
        this.armed = false;
        this.direction = 0;
        this.pending = 0;
    }

    get status() {
        if (this.armed) return 'armed';
        if (this.active > 0) return 'active';
        return this.charged ? 'ready' : 'spent';
    }

    beginGlide(offset) {
        this.armed = false;
        this.active = this.skill.duration + offset;
    }

    activate(run, grounded) {
        const { skill } = this;
        this.requested = false;
        if (skill.id === 'glide' && (this.active || this.armed)) {
            this.charged = this.armed;
            this.armed = false;
            this.active = 0;
            return;
        }
        if (!this.charged || (grounded && skill.id !== 'dash')) return;
        this.charged = false;
        if (skill.id === 'glide' && run.player.vy < 0) {
            this.armed = true;
            return;
        }
        if (skill.id === 'dash' && this.direction) run.player.facing = this.direction;
        if (skill.id === 'dash') run.fx.emit(run, 'dash', run.player.x, run.player.y - 29);
        this.active = skill.duration;
        this.cooldown = skill.cooldown ?? 0;
        if (skill.id === 'leap') {
            run.fx.emit(run, 'jump');
            run.player.vy = Math.min(run.player.vy, -skill.power);
            this.arc = true;
            run.buffer = run.grace = 0;
        }
    }

    move(run, dt, dx) {
        const { player: p, rules } = run;
        const { skill } = this;
        if (dx && !(this.active && skill.id === 'dash')) p.facing = Math.sign(dx);
        const jumping = run.buffer > 0 && run.grace > 0;
        if (jumping) {
            run.fx.emit(run, 'jump');
            p.vy = -rules.jump;
            run.buffer = run.grace = 0;
            run.ground = -1;
            this.arc = true;
        }
        if (this.requested) {
            this.pending = skill.id === 'dash' ? rules.skillBuffer : 0;
            this.activate(run, run.ground >= 0);
        } else if (this.pending && this.charged) this.activate(run, run.ground >= 0);
        this.pending = this.active ? 0 : Math.max(0, this.pending - dt);
        if (!this.pending) this.direction = 0;
        const dash = skill.id === 'dash' ? Math.min(dt, this.active) : 0;
        const travel = dash ? dash * skill.speed : 0;
        const x = p.x + p.facing * travel + dx * rules.speed * (dt - dash);
        p.x = Math.max(18, Math.min(run.route.width - 18, x));
        this.dy = vertical(run, dt, dash);
        this.active = this.active > dt + 1e-9 ? this.active - dt : 0;
        this.cooldown = this.cooldown > dt + 1e-9 ? this.cooldown - dt : 0;
        this.landing = Math.max(0, this.landing - dt);
        // Conserva el margen de salto mientras el dash sale de un borde.
        if (!dash) run.grace -= dt;
        run.buffer -= dt;
    }

    support(landed) {
        this.armed = false;
        if (landed) this.landing = 0.16;
        this.arc = false;
        if (this.skill.id !== 'dash') this.active = 0;
        if (!this.cooldown) this.charged = true;
    }
}
