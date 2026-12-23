import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { Flight } from '#game/flight';
import { PlatformRun } from '#game/platforms';

const rules = JSON.parse(readFileSync(new URL('../../pantano/assets/juego.json', import.meta.url)));
const size = { width: 1080, height: 600 };
const idle = { dx: 0, dy: 0 };
const near = (a, b) => assert.ok(Math.abs(a - b) < 1e-5, a + ' frente a ' + b);

test('vuelo y garza recorren 168 unidades en cualquier dirección, también al deslizar', () => {
    for (const dx of [-1, 0, 1]) for (const dy of [-1, 0, 1]) {
        if (!dx && !dy) continue;
        const flight = new Flight(rules, size);
        flight.nextSpawn = Infinity;
        const run = new PlatformRun(rules, size);
        run.ground = -1;
        Object.assign(run.player, { x: 1870, y: 248 });
        for (const game of [flight, run]) {
            const { x, y } = game.player;
            game.update(.06, { ...idle, dash: true, aim: { x: dx, y: dy } });
            game.update(.10, { dx: -dx, dy: -dy });
            near(game.player.x - x, 168 * dx / Math.hypot(dx, dy));
            near(game.player.y - y, 168 * dy / Math.hypot(dx, dy));
            assert.equal(game.dash.ready, false);
        }
    }
});

test('la garza separa el segundo salto del dash y recupera ambos al posarse', () => {
    const run = new PlatformRun(rules, size);
    run.update(.16, { dash: true, dy: -1 });
    assert.equal(run.motion.charged, true);
    run.update(.10, { jump: true });
    assert.ok(run.player.vy < 0 && !run.motion.charged);
    run.update(.6, { dash: true, dx: 0, dy: -1 });
    assert.ok(!run.dash.ready);
    run.update(.6, {});
    assert.ok(run.dash.ready && run.motion.charged);
    for (const bird of [1, 2]) assert.equal(new PlatformRun(rules, size, bird).dash, null);
});

test('vuelo limita el dash en los bordes, espera la recarga y admite otro impulso', () => {
    const game = new Flight(rules, size);
    game.nextSpawn = Infinity;
    game.player.x = 100;
    game.update(.16, { dx: -1, dy: 0, dash: true });
    near(game.player.x, 44);
    game.update(.2, { ...idle, dash: true, aim: { x: 1, y: 0 } });
    near(game.player.x, 44);
    game.update(1.44, idle);
    assert.ok(game.dash.ready);
    game.update(.16, { ...idle, dash: true, aim: { x: 1, y: 0 } });
    near(game.player.x, 212);
});

test('el techo limita el dash y los residuos siguen causando impactos', () => {
    const run = new PlatformRun(rules, size);
    Object.assign(run.player, { y: 207 });
    run.ground = -1;
    run.update(.16, { dy: -1, dash: true });
    near(run.player.y, rules.platforms.ceiling);
    const flight = new Flight(rules, size);
    flight.spawn();
    Object.assign(flight.hazards[0], { x: 635, y: 300, vx: 0, vy: 0, warning: 0 });
    flight.update(.16, { dash: true, dx: 1, dy: 0 });
    assert.ok(flight.over && flight.elapsed < .16);
});

test('el apoyo frágil avisa, se hunde y reaparece sin perder la pluma', () => {
    const run = new PlatformRun(rules, size);
    run.checkpoint = run.safe = 5;
    run.respawn();
    run.update(.64, { dx: 1, jump: true });
    run.update(.25, {});
    assert.equal(run.ground, 6);
    const count = run.remaining.size;
    run.update(1.1, {});
    assert.ok(run.pads[6].hidden);
    run.update(.7, {});
    assert.equal(run.checkpoint, 5);
    assert.equal(run.remaining.size, count);
    run.update(2, {});
    assert.ok(!run.pads[6].hidden);
});
