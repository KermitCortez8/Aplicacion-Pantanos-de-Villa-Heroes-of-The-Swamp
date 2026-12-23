const names = { jump: 'salto', dash: 'impulso', gold: 'premio', win: 'meta', hurt: 'golpe', splash: 'agua' };

// Cada sonido se prepara con el primer gesto. La música conserva su propia posición.
export class Sounds {
    constructor() {
        this.clips = new Map();
        this.last = 0;
        this.nodes = new Set();
    }

    prepare() {
        this.stop();
        if (this.context?.state === 'suspended') this.context.resume().catch(() => {});
        if (this.context || !window.AudioContext) return;
        try {
            this.context = new AudioContext();
            for (const node of document.querySelectorAll('[data-effect]')) {
                fetch(node.dataset.effect).then(r => r.arrayBuffer())
                    .then(data => this.context.decodeAudioData(data))
                    .then(buffer => this.clips.set(node.id, buffer)).catch(() => {});
            }
        } catch { this.context = null; }
    }

    play(run, enabled) {
        if (this.run !== run) {
            this.run = run;
            this.last = 0;
        }
        for (const event of run.fx.events) {
            if (event.id <= this.last) continue;
            this.last = event.id;
            if (enabled) this.cue(names[event.kind]);
        }
        if (enabled && run.over && run.lives !== undefined) {
            if (run.lives) this.cue('meta');
            else this.cue('derrota', .24);
        }
    }

    cue(name, delay = 0) {
        const clip = this.clips.get(name);
        if (!clip || this.context.state !== 'running') return;
        const sound = this.context.createBufferSource();
        const gain = this.context.createGain();
        sound.buffer = clip;
        gain.gain.value = name === 'meta' ? .32 : .48;
        sound.connect(gain).connect(this.context.destination);
        this.nodes.add(sound);
        sound.onended = () => this.nodes.delete(sound);
        sound.start(this.context.currentTime + delay);
    }

    stop() {
        for (const sound of this.nodes) sound.stop();
        this.nodes.clear();
    }
}
