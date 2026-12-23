import { test } from 'node:test';
import assert from 'node:assert/strict';
import { Music } from '#game/music';

function player() {
    return {
        currentTime: 0, starts: [], paused: true,
        async play() { this.starts.push(this.currentTime); this.paused = false; },
        pause() { this.paused = true; },
    };
}

test('continuar conserva la posición y reintentar empieza en cero', () => {
    const audio = player();
    const music = new Music(audio, true);
    music.start();
    audio.currentTime = 7.5;
    music.pause();
    assert.equal(audio.paused, true);
    music.resume();
    music.stop();
    assert.equal(audio.paused, true);
    assert.equal(audio.currentTime, 0);
    music.start();
    assert.deepEqual(audio.starts, [0, 7.5, 0]);
});

test('el silencio se respeta en el menú, la pausa y el siguiente intento', () => {
    const audio = player();
    const music = new Music(audio, true);
    music.toggle();
    music.start();
    music.pause();
    music.toggle();
    assert.deepEqual(audio.starts, []);
    music.resume();
    music.toggle();
    music.stop();
    music.start();
    assert.deepEqual(audio.starts, [0]);
    music.toggle();
    assert.deepEqual(audio.starts, [0, 0]);
});

test('un fallo avisa una vez y una reproducción obsoleta no interrumpe la partida', async () => {
    const audio = player();
    let errors = 0;
    audio.play = async () => { throw Error('bloqueado'); };
    const music = new Music(audio, true, () => { errors++; });
    music.start();
    music.stop();
    music.start();
    await new Promise(resolve => setImmediate(resolve));
    assert.equal(errors, 1);
});
