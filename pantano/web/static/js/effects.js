// Estado visual por intento. El reloj de la simulación congela los efectos en pausa.
export class Effects {
    constructor() {
        this.events = [];
        this.sequence = 0;
    }

    emit(run, kind, x = run.player.x, y = run.player.y) {
        const time = run.elapsed;
        const id = ++this.sequence;
        this.events = this.events.filter(e => time - e.time < 1.1).slice(-15);
        this.events.push({ kind, time, id, x, y });
    }
}
