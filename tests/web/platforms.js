import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { PlatformRun } from '#game/platforms';
import { Records } from '#game/records';

const rules = JSON.parse(readFileSync(new URL('../../pantano/assets/juego.json', import.meta.url)));
const start = () => new PlatformRun(rules, { width: 1080, height: 600 });

test('las 33 plumas y los tres banderines son alcanzables con el teclado', () => {
    for (const fps of [30, 60, 144]) {
        const run = start();
        const visited = new Set();
        for (let i = 0; i < 80 * fps && !run.over; i++) {
            visited.add(run.stage.level);
            const next = run.pads[Math.min(run.checkpoint + 1, run.pads.length - 1)];
            const delta = next.center - run.player.x;
            const dx = Math.abs(delta) > 160 / fps ? Math.sign(delta) : 0;
            run.update(1 / fps, { dx, jump: run.ground >= 0 && next !== run.pads[run.ground] });
        }
        assert.deepEqual([...visited], [1, 2, 3]);
        assert.ok(run.elapsed > 50);
        assert.equal(run.over, true);
        assert.equal(run.remaining.size, 0);
        const time = run.elapsed;
        run.update(1, { dx: 1 });
        assert.equal(run.elapsed, time);
    }
});

test('caer conserva plumas y devuelve el ave al último apoyo', () => {
    const run = start();
    run.update(.65, { dx: 1, jump: true });
    run.update(.15, { dx: 0 });
    assert.equal(run.ground, 1);
    assert.equal(run.remaining.size, 7);
    run.update(.32, { dx: 1 });
    run.update(.6, { dx: 0 });
    assert.equal(run.ground, 1);
    assert.equal(run.player.x, run.pads[1].center);
    assert.equal(run.remaining.size, 7);
    run.resize({ width: 600, height: 1200 });
    assert.equal(run.player.x, run.pads[1].center);
    run.checkpoint = run.pads.length - 1;
    run.respawn();
    run.update(.1, { dx: 0 });
    assert.ok(run.atFlag && run.index === 0 && !run.over);
});

test('el pato tiene margen en los bordes y antes del aterrizaje, sin doble salto', () => {
    const run = new PlatformRun(rules, {}, 1);
    run.update(.35, { dx: 1 });
    assert.equal(run.ground, -1);
    run.update(.2, { dx: 1, jump: true });
    assert.ok(run.player.vy < 0);
    run.update(.02, { dx: 1, jump: true });
    assert.ok(run.player.vy > -400);
    const buffered = new PlatformRun(rules, {}, 1);
    buffered.update(.74, { dx: 0, jump: true });
    buffered.update(.12, { dx: 0, jump: true });
    assert.ok(buffered.player.vy < 0);
});

test('las mejores rutas usan el menor tiempo y no cambian las marcas de vuelo', () => {
    const store = new Map();
    const storage = { getItem: k => store.get(k), setItem: (k, v) => store.set(k, v) };
    const flight = new Records(storage);
    flight.finish(47);
    flight.add('Ave', 47);
    const route = new Records(storage, true);
    for (const score of [21, 19, 27, 20, 23, 17, 41]) {
        route.finish(score);
        route.add('Villa', score);
    }
    const saved = new Records(storage, true);
    assert.equal(saved.record, 17);
    assert.deepEqual(saved.scores.map(s => s.score), [17, 19, 20, 21, 23]);
    saved.clear();
    assert.equal(new Records(storage, true).record, 17);
    assert.deepEqual(new Records(storage).scores, [{ name: 'Ave', score: 47 }]);
});
