import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { PlatformRun } from '#game/platforms';
import { cameraLeft, guidance, updateEnemies } from '#game/route';
import { Records } from '#game/records';

const rules = JSON.parse(readFileSync(new URL('../../pantano/assets/juego.json', import.meta.url)));
const start = () => new PlatformRun(rules, { width: 1080, height: 600 });

test('la cámara alcanza la bandera y la guía señala las plumas olvidadas', () => {
    const run = start();
    for (let level = 0; level < 3; level++) {
        run.enter(level);
        assert.equal(run.pads.length, 22 + 6 * level);
        assert.equal(run.remaining.size, 8 + 3 * level);
        assert.equal(run.route.enemies.length, [4, 6, 9][level]);
        assert.equal(cameraLeft(run, 1080), 0);
        run.checkpoint = run.pads.length - 1;
        run.respawn();
        assert.ok(guidance(run).back);
        assert.equal(cameraLeft(run, 530), run.route.width - 530);
        run.remaining.clear();
        assert.equal(guidance(run).tip, '¡A la bandera!');
    }
});

test('el aceite devuelve al último apoyo y protege sin quitar plumas', () => {
    const run = start();
    run.checkpoint = 3;
    run.remaining.delete(1);
    run.remaining.delete(2);
    run.respawn();
    assert.ok(guidance(run).warning);
    run.update(.3, { dx: 1 });
    assert.ok(run.route.shield > 1 && run.route.reason.includes('Aceite'));
    assert.equal(run.checkpoint, 3);
    assert.equal(run.remaining.size, 6);
    assert.equal(run.motion.status, 'ready');
    const enemy = run.route.enemies[0];
    run.player.x = enemy.x;
    run.player.y = enemy.y + 29;
    assert.equal(updateEnemies(run, 0), false);
    assert.equal(updateEnemies(run, rules.platforms.protection), true);
    run.enter(1);
    assert.equal(run.route.shield, 0);
    const jumper = run.route.enemies.find(e => e.jumping);
    const y = jumper.y;
    run.update(.4, {});
    assert.notEqual(jumper.y, y);
});

test('la ruta larga no altera los tiempos de las rutas originales', () => {
    const data = new Map([['platforms.record', '14.5']]);
    const storage = { getItem: k => data.get(k), setItem: (k, v) => data.set(k, v) };
    const records = new Records(storage, true);
    assert.equal(records.record, 0);
    assert.equal(records.finish(70), true);
    assert.equal(data.get('platforms.record'), '14.5');
    assert.equal(new Records(storage, true).record, 70);
});
