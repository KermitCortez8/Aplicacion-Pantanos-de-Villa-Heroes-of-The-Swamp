import { formatTime } from '#game/records';
import { byId } from '#game/view';

function scoreRow({ name, score }, index) {
    const row = document.createElement('li');
    const rank = document.createElement('b');
    const time = document.createElement('time');
    rank.textContent = index + 1;
    time.textContent = formatTime(score);
    row.append(rank, name, time);
    return row;
}

function scoreNote(records) {
    if (!records.scores.length) return 'Aún no hay puntajes. Guarda tu nombre al terminar una partida.';
    return records.persistent
        ? (records.fastest ? 'Los 5 recorridos más rápidos.' : 'Los 5 mejores tiempos en este navegador.')
        : 'Mejores tiempos de esta sesión.';
}

export function createScoreboard(records) {
    const entry = byId('entry');
    const result = byId('over');
    let finalScore;
    function select(next) {
        records = next;
        const empty = records.fastest && !records.record;
        byId('record').textContent = empty ? '--:--.--' : formatTime(records.record);
        byId('scores-title').textContent = records.fastest ? 'Plataformas' : 'Puntajes';
    }

    function render() {
        byId('confirm').hidden = true;
        byId('clear').hidden = !records.scores.length;
        byId('score-note').textContent = scoreNote(records);
        byId('ranking').replaceChildren(...records.scores.map(scoreRow));
    }

    function finish(score, run) {
        const lost = run.lives === 0;
        result.classList.toggle('defeat', lost);
        byId('final-time').textContent = formatTime(score);
        if (lost) {
            entry.hidden = true;
            byId('over-title').textContent = 'Fin de partida';
            byId('message').textContent = 'Sin corazones · ' + run.level.name;
            const total = run.level.feathers.length;
            byId('saved').textContent = `Plumas del nivel: ${total - run.remaining.size} de ${total}`;
            result.showModal();
            return;
        }
        byId('over-title').textContent = records.fastest ? '¡Ruta completada!' : 'Fin del vuelo';
        finalScore = score;
        const best = records.finish(score);
        const record = formatTime(records.record);
        byId('record').textContent = record;
        byId('message').textContent = best ? '¡Nuevo récord!' : 'Récord ' + record;
        entry.hidden = !records.qualifies(score);
        byId('saved').textContent = entry.hidden ? 'No entraste en los cinco primeros esta vez.' : '';
        byId('name').value = '';
        result.showModal();
    }

    entry.addEventListener('submit', event => {
        event.preventDefault();
        if (!result.open || entry.hidden) return;
        if (!records.add(byId('name').value, finalScore)) return;
        entry.hidden = true;
        byId('saved').textContent = records.persistent
            ? '¡Puntaje guardado!' : 'Guardado solo durante esta sesión.';
        result.querySelector('.primary').focus();
    });

    function confirmClear() {
        byId('clear').hidden = true;
        byId('confirm').hidden = false;
        byId('confirm').querySelector('button').focus();
    }

    function clear() {
        records.clear();
        render();
    }

    return { select, finish, render, confirmClear, clear };
}
