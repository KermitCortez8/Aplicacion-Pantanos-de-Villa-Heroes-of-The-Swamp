import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { Flight } from '#game/flight';
import { formatTime, Records, scoreTime } from '#game/records';
import { stageAt } from '#game/clock';

const rules = JSON.parse(readFileSync(new URL('../../pantano/assets/juego.json', import.meta.url)));
const flight = () => new Flight(rules, { width: 1080, height: 600 }, () => 0.99);

test('el cronómetro y la clasificación conservan las centésimas completas', () => {
    assert.equal(formatTime(59.999), '00:59.99');
    assert.equal(formatTime(60), '01:00.00');
    assert.equal(formatTime(64.9), '01:04.90');
    assert.equal(scoreTime(1.159), 1.15);
    const data = new Map([['record', '12']]);
    const storage = { getItem: k => data.get(k), setItem: (k, v) => data.set(k, v) };
    const records = new Records(storage);
    assert.equal(records.finish(12.009), false);
    assert.equal(records.finish(12.018), true);
    records.add('A', 12.01);
    records.add('B', 12.02);
    const saved = new Records(storage);
    assert.equal(saved.record, 12.02);
    assert.deepEqual(saved.scores.map(row => row.score), [12.02, 12.01]);
});

test('cada nivel presenta su nuevo residuo en el turno normal de aparición', () => {
    const game = flight();
    let level = 1;
    for (const [at, kind] of [[15, 'botella'], [35, 'lata'], [60, 'bidon']]) {
        game.elapsed = at - 0.01;
        game.spawn();
        assert.notEqual(game.hazards.at(-1).kind, kind);
        assert.equal(stageAt(game.elapsed, rules).level, level);
        game.elapsed = at;
        game.spawn();
        const hazard = game.hazards.at(-1);
        assert.equal(hazard.kind, kind);
        assert.equal(hazard.warning, rules.warning);
        assert.deepEqual(stageAt(at, rules), { level: ++level, progress: 0 });
    }
    assert.deepEqual(stageAt(200, rules), { level: 4, progress: 1 });
    assert.equal(flight().unlocked, 2);
});

test('el ritmo es gradual y el límite de objetos no acumula apariciones', () => {
    const game = flight();
    for (const [at, interval] of [[0, 1.35], [50, 1.035], [100, 0.72], [150, 0.72]]) {
        game.elapsed = game.nextSpawn = at;
        game.spawn();
        assert.ok(Math.abs(game.nextSpawn - at - interval) < 1e-8);
    }
    for (let i = 0; i < 20; i++) game.spawn();
    assert.equal(game.hazards.length, rules.maxHazards);
    assert.ok(game.nextSpawn > game.elapsed);
});
