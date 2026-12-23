const LIMIT = 5;
const validTime = value => Number.isFinite(value) && value >= 0 && value <= Number.MAX_SAFE_INTEGER / 100;
const ticks = seconds => Math.floor(seconds * 100 + 1e-7);
const pad = number => String(number).padStart(2, '0');

export function scoreTime(seconds) {
    return ticks(seconds) / 100;
}

export function formatTime(seconds) {
    const value = ticks(seconds);
    return pad(Math.floor(value / 6000)) + ':' + pad(Math.floor(value / 100) % 60)
        + '.' + pad(value % 100);
}

export class Records {
    constructor(storage, fastest = false) {
        this.fastest = fastest;
        this.prefix = fastest ? 'platforms.tide.' : '';
        this.compare = fastest ? (a, b) => a - b : (a, b) => b - a;
        this.storage = storage;
        this.persistent = Boolean(storage);
        // Keep the original keys and { name, score } entries from the 2024 game.
        const list = this.read('scores', []);
        this.scores = Array.isArray(list) ? list.filter(entry =>
            typeof entry?.name === 'string' && entry.name.trim() && validTime(entry.score) && (!fastest || entry.score >= 0.01)
        ).map(({ name, score }) => ({ name: name.trim().slice(0, 12), score: scoreTime(score) }))
            .sort((a, b) => this.compare(a.score, b.score)).slice(0, LIMIT) : [];
        const best = this.read('record', 0);
        this.record = [validTime(best) && scoreTime(best), this.scores[0]?.score]
            .filter(Boolean).sort(this.compare)[0] || 0;
    }

    read(key, fallback) {
        try {
            const stored = this.storage?.getItem(this.prefix + key);
            return stored == null ? fallback : JSON.parse(stored);
        } catch {
            return fallback;
        }
    }

    write(key, value) {
        try {
            this.storage?.setItem(this.prefix + key, JSON.stringify(value));
        } catch {
            this.persistent = false;
        }
    }

    finish(seconds) {
        if (!validTime(seconds)) return false;
        seconds = scoreTime(seconds);
        if (!seconds || (this.record && this.compare(seconds, this.record) >= 0)) return false;
        this.record = seconds;
        this.write('record', seconds);
        return true;
    }

    qualifies(score) {
        if (this.fastest && !score) return false;
        return this.scores.length < LIMIT || this.compare(score, this.scores.at(-1).score) < 0;
    }

    add(name, score) {
        name = name.trim().slice(0, 12);
        if (!name || !validTime(score)) return false;
        score = scoreTime(score);
        if (!this.qualifies(score)) return false;
        this.scores.push({ name, score });
        this.scores.sort((a, b) => this.compare(a.score, b.score));
        this.scores = this.scores.slice(0, LIMIT);
        this.write('scores', this.scores);
        return true;
    }

    clear() {
        this.write('record', this.record);
        this.scores = [];
        this.write('scores', []);
    }
}
