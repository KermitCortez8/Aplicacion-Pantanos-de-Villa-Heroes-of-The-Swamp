import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { PlatformRun } from '#game/platforms';

const rules = JSON.parse(readFileSync(new URL('../../pantano/assets/juego.json', import.meta.url)));
const start = bird => new PlatformRun(rules, { width: 1080, height: 600 }, bird);

test('dash combinado con salto, dirección fija y distancia estable', () => {
    for (const fps of [30, 60, 144]) {
        const game = start(1);
        const origin = game.player.x;
        for (let i = 0; i < fps / 4; i++) {
            game.update(1 / fps, { jump: !i, skill: !i });
        }
        assert.ok(Math.abs(game.player.x - origin - 138) < .001);
        assert.equal(game.motion.status, 'spent');
        game.update(.1, { skill: true });
        assert.ok(Math.abs(game.player.x - origin - 138) < .001);
        game.update(.5, {});
        assert.equal(game.ground, 1);
        assert.equal(game.motion.status, 'ready');
        game.update(.05, { dx: -1, skill: true });
        game.update(.05, { dx: 1 });
        assert.equal(game.player.facing, -1);
        game.update(.05, {});
        assert.ok(Math.abs(game.player.x - origin) < .001);
        game.update(.06, {});
        game.update(.02, { jump: true });
        assert.ok(game.player.vy < 0);
    }
});

test('un dash aéreo frena la caída y recarga al tocar tierra tras el enfriamiento', () => {
    const game = start(1);
    game.update(.52, { jump: true });
    assert.ok(game.player.vy > 0);
    const y = game.player.y;
    game.update(.1, { skill: true });
    assert.equal(game.player.y, y);
    assert.equal(game.motion.status, 'active');
    game.update(.6, {});
    assert.equal(game.motion.status, 'ready');
    game.update(.03, { skill: true });
    game.respawn();
    assert.equal(game.motion.status, 'ready');
});

test('la garza recupera altura una vez por salto y respeta el techo', () => {
    const game = start(0);
    game.update(.01, { skill: true });
    assert.equal(game.motion.status, 'ready');
    game.update(.46, { jump: true });
    const y = game.player.y;
    game.update(.25, { skill: true });
    assert.ok(game.player.y < y - 50);
    game.update(.15, { skill: true });
    assert.ok(game.player.vy > 0);
    game.update(1, {});
    assert.equal(game.motion.status, 'ready');
    game.enter(2);
    game.checkpoint = game.pads.length - 1;
    game.respawn();
    game.update(.43, { jump: true });
    game.update(.12, { skill: true });
    assert.ok(game.player.y >= game.rules.ceiling);
});

test('el pelícano planea temporalmente y no puede encadenar planeos', () => {
    const game = start(2);
    game.update(.44, { jump: true });
    game.update(.54, { skill: true });
    assert.equal(game.player.vy, 85);
    game.update(.4, {});
    assert.ok(game.player.vy > 85);
    game.update(.01, { skill: true });
    assert.ok(game.player.vy > 85 && !game.motion.active);
    game.update(.5, {});
    assert.equal(game.motion.status, 'ready');
});
