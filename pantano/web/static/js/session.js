import { clearOrders } from '#game/maneuvers';
import { Sounds } from '#game/sounds';
import { scoreTime } from '#game/records';
import { renderTime } from '#game/clock';
import { byId, closePanel, renderCountdown, renderState } from '#game/view';

/** Un solo bucle por intento. Continuar conserva la partida y la posición de la pista. */
export function createSession({ rules, controls, scene, music, picker, scoreboard, createRun }) {
    const effects = new Sounds();
    let state = 'menu';
    let run = null, animation;
    let countdown = 0, lastFrame = 0;

    function change(next) {
        state = next;
        renderState(state);
        if (state === 'ready' || state === 'playing') return;
        cancelAnimationFrame(animation);
        controls.reset();
        clearOrders(run);
        effects.stop();
        if (state === 'paused') music.pause();
        else music.stop();
    }

    function prepare(seconds) {
        effects.prepare();
        countdown = seconds;
        renderCountdown(seconds);
        change('ready');
        lastFrame = performance.now();
        animation = requestAnimationFrame(tick);
    }

    function start() {
        if (byId('play').disabled || !['menu', 'over'].includes(state)) return;
        closePanel();
        document.activeElement.blur();
        run = createRun(rules, scene.fit(rules.shortSide), picker.index);
        renderTime(0, rules, run.stage);
        prepare(rules.countdown);
        music.start();
    }

    function pause() {
        if (!['playing', 'ready'].includes(state)) return;
        change('paused');
        byId('paused-time').textContent = byId('time').textContent;
        byId('paused').showModal();
    }

    function resume() {
        if (state !== 'paused') return;
        closePanel();
        prepare(Math.max(1, countdown));
        music.resume();
    }

    function menu() {
        closePanel();
        change('menu');
        run = null;
        byId('play').focus({ preventScroll: true });
    }

    function resize() {
        if (!run) return;
        controls.reset();
        clearOrders(run);
        run.resize(scene.fit(rules.shortSide));
        scene.draw(run, picker.index, state !== 'ready');
    }

    function tick(now) {
        const dt = Math.max(0, (now - lastFrame) / 1000);
        lastFrame = now;
        if (dt > 0.5) return pause();
        if (state === 'ready') {
            countdown -= dt;
            if (countdown <= 0) change('playing');
            else renderCountdown(countdown);
        } else if (state === 'playing') {
            run.preview = controls.preview();
            run.update(dt, controls.read(run.size));
            renderTime(run.elapsed, rules, run.stage);
        } else return;

        scene.draw(run, picker.index, state === 'playing');
        if (run.over) {
            change('over');
            scoreboard.finish(scoreTime(run.elapsed), run);
        } else {
            animation = requestAnimationFrame(tick);
        }
        effects.play(run, music.enabled);
    }

    byId('sound').addEventListener('click', () => effects.stop());
    return { get state() { return state; }, start, pause, resume, menu, resize };
}
