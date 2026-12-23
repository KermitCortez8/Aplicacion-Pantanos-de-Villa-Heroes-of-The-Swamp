import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { gesture, project } from '#game/aim';
import { PlatformRun } from '#game/platforms';
import { Flight } from '#game/flight';

const rules = JSON.parse(readFileSync(new URL('../../pantano/assets/juego.json', import.meta.url)));
const size = { width: 1080, height: 600 };
const near = (a, b) => assert.ok(Math.abs(a - b) < 1e-6, a + ' frente a ' + b);

function advance(run, seconds, fps, command) {
    while (seconds > 1e-9) {
        const dt = Math.min(1 / fps, seconds);
        run.update(dt, command);
        command = { dx: command.dx };
        seconds -= dt;
    }
}

test('misma altura y mismo avance al terminar el dash entre dos cuadros', () => {
    const samples = [];
    for (const fps of [30, 60, 90, 120, 144, 240]) {
        const r = new PlatformRun(rules, size);
        advance(r, .44, fps, { jump: true });
        advance(r, .30, fps, { jump: true });
        samples.push(r.player.y);
        r.player.y = 240;
        const x = r.player.x;
        advance(r, .25, fps, { dx: 1, dash: true });
        near(r.player.x - x, 168 + .09 * 310);
    }
    for (const y of samples) near(y, samples[0]);
});

test('gesto libre, corrección de ejes y guía sin alterar el juego', () => {
    assert.equal(gesture(3, 2), null);
    assert.deepEqual(gesture(49, -53), { x: 1, y: -1 });
    const vector = gesture(18, -60);
    near(vector.x / vector.y, -.3);
    const run = new PlatformRun(rules, size);
    const before = JSON.stringify(run);
    const end = project(run, vector);
    assert.equal(JSON.stringify(run), before);
    run.update(.16, { dash: true, aim: vector });
    near(run.player.x, end.x);
    near(run.player.y - 30, end.y);
});

test('el pelícano guarda todo el planeo para la bajada y lo corta voluntariamente', () => {
    const r = new PlatformRun(rules, size, 2);
    r.update(.37, { jump: true, skill: true });
    assert.equal(r.motion.status, 'armed');
    r.update(.08, {});
    assert.ok(r.motion.active > .87);
    r.update(.03, { skill: true });
    assert.equal(r.motion.status, 'spent');
    r.update(.05, { skill: true });
    assert.ok(r.player.vy > 85 && !r.motion.active);
});

test('la recarga acepta una pulsación cercana y descarta las antiguas', () => {
    for (const gap of [.06, .12]) {
        const f = new Flight(rules, size);
        f.nextSpawn = Infinity;
        f.update(1.8 - gap, { dash: true, dx: 1 });
        const x = f.player.x;
        f.update(gap + .16, { dash: true, aim: { x: -1, y: 0 } });
        near(f.player.x - x, gap < .09 ? -168 : 0);
    }
});

test('la garza encadena el salto al final del impulso y no gasta carga contra el suelo', () => {
    const r = new PlatformRun(rules, size);
    r.update(.01, { dash: true, dy: 1 });
    assert.ok(r.dash.ready);
    r.update(.11, { dash: true, dy: -1 });
    r.update(.07, { jump: true });
    assert.ok(r.player.vy < 0 && !r.motion.charged);
});
