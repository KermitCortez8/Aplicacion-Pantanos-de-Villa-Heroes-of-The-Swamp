import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { Flight, worldSize } from '#game/flight';

const rules = JSON.parse(readFileSync(new URL('../../pantano/assets/juego.json', import.meta.url)));
const size = { width: 1080, height: 600 };
const idle = { dx: 0, dy: 0 };
const flight = () => new Flight(rules, size, () => 0.25);

test('la distancia diagonal es la misma a 30, 60 y 144 Hz', () => {
    for (const fps of [30, 60, 144]) {
        const game = flight();
        for (let frame = 0; frame < fps; frame++) game.update(1 / fps, { dx: 1, dy: 1 });
        const distance = Math.hypot(game.player.x - 540, game.player.y - 300);
        assert.ok(Math.abs(distance - rules.speed) < 1e-6);
        assert.ok(Math.abs(game.elapsed - 1) < 1e-6);
    }
});

test('los cuatro bordes producen obstáculos con coordenadas y velocidades válidas', () => {
    for (let edge = 0; edge < 4; edge++) {
        const game = new Flight(rules, size, () => (edge + 0.5) / 4);
        game.spawn();
        const item = game.hazards[0];
        assert.equal(item.edge, edge);
        assert.ok([item.x, item.y, item.vx, item.vy].every(Number.isFinite));
        assert.ok([item.vy, -item.vx, -item.vy, item.vx][edge] > 0);
    }
});

test('el aviso no mata, el impacto sí y detiene el reloj', () => {
    const game = flight();
    game.spawn();
    Object.assign(game.hazards[0], { x: 540, y: 300, vx: 0, vy: 0 });
    game.update(0.4, idle);
    assert.equal(game.over, false);
    game.update(0.4, idle);
    assert.equal(game.over, true);
    const time = game.elapsed;
    game.update(5, idle);
    assert.equal(game.elapsed, time);
    assert.equal(flight().elapsed, 0);
});

test('el gesto se detiene en el destino y el ave se mantiene en pantalla al girar', () => {
    const game = flight();
    const target = { x: 564, y: 300 };
    game.update(0.2, { target });
    assert.equal(game.player.x, target.x);
    game.update(1, { dx: 0, dy: -1 });
    assert.equal(game.player.y, rules.birdSize / 2);
    game.resize(worldSize(320, 510, rules.shortSide));
    assert.ok(game.player.y >= rules.birdSize / 2);
    assert.equal(game.size.width, 600);
});

test('elimina los residuos fuera del área y limita la dificultad', () => {
    const game = flight();
    game.spawn();
    Object.assign(game.hazards[0], { x: -120, warning: 0 });
    game.update(0.05, idle);
    assert.equal(game.hazards.length, 0);
    game.elapsed = 500;
    game.nextSpawn = 500;
    game.spawn();
    assert.equal(game.nextSpawn, 500 + rules.minInterval);
});
