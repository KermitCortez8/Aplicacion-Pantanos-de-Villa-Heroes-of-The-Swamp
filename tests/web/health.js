import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { PlatformRun } from '#game/platforms';

const rules = JSON.parse(readFileSync(new URL('../../pantano/assets/juego.json', import.meta.url)));

function fall(run) {
    run.ground = -1;
    run.player.y = run.rules.water;
    run.update(.05, {});
}

test('el mismo choque no drena vidas y la bandera no repone corazones', () => {
    const run = new PlatformRun(rules, {});
    assert.equal(run.lives, 3);
    run.checkpoint = 3;
    run.respawn();
    run.update(.3, { dx: 1 });
    assert.equal(run.lives, 2);
    assert.equal(run.fx.events.at(-1).kind, 'hurt');
    run.update(.3, { dx: 1 });
    assert.equal(run.lives, 2);
    run.remaining.clear();
    run.checkpoint = run.pads.length - 1;
    run.respawn();
    run.update(.05, {});
    assert.equal(run.index, 1);
    assert.equal(run.lives, 2);
    assert.equal(run.fx.events.at(-1).kind, 'win');
});

test('la última caída detiene el tiempo y evita otra reaparición para todas las aves', () => {
    for (const i of rules.birds.keys()) {
        const run = new PlatformRun(rules, {}, i);
        run.remaining.delete(1);
        for (const lives of [2, 1, 0]) {
            fall(run);
            assert.equal(run.lives, lives);
            assert.equal(run.over, !lives);
            assert.equal(run.remaining.has(1), false);
        }
        const end = run.elapsed;
        assert.ok(run.player.y >= run.rules.water);
        run.update(1, { dx: 1, jump: true });
        assert.equal(run.elapsed, end);
        assert.equal(run.lives, 0);
        assert.deepEqual(run.fx.events.map(e => e.kind), ['splash', 'splash', 'splash']);
    }
});
