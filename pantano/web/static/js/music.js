/** One soundtrack per game. Only a new attempt seeks back to the start. */
export class Music {
    constructor(audio, enabled, onError = () => {}) {
        this.audio = audio;
        this.audio.volume = 0.24;
        this.enabled = enabled;
        this.onError = onError;
        this.active = false;
        this.request = 0;
    }

    start() {
        this.audio.currentTime = 0;
        this.resume();
    }

    resume() {
        this.active = true;
        if (this.enabled) this.play();
    }

    pause() {
        this.active = false;
        this.request++;
        this.audio.pause();
    }

    stop() {
        this.pause();
        this.audio.currentTime = 0;
    }

    toggle() {
        this.enabled = !this.enabled;
        if (!this.active) return;
        if (this.enabled) this.play();
        else {
            this.request++;
            this.audio.pause();
        }
    }

    async play() {
        const request = ++this.request;
        try {
            await this.audio.play();
        } catch (error) {
            // A pause, mute or retry can supersede a pending play() promise.
            if (request === this.request && error.name !== 'AbortError') this.onError();
        }
    }
}
