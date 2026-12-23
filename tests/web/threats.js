import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { PlatformRun } from '#game/platforms';
import { updateTide } from '#game/boss';
import { updateThreats } from '#game/threats';

const rules = JSON.parse(readFileSync(new URL('../../pantano/assets/juego.json', import.meta.url)));

test('la red se rompe, la nube frena y el escudo bloquea impactos', () => {
    const run = new PlatformRun(rules, {});
    run.enter(1);
    const { route, player } = run;
    function touch(kind) {
        const item = route.threats.find(t => t.kind === kind);
        Object.assign(player, { x: item.x, y: item.y + 29 });
        return updateThreats(run, 0);
    }
    updateThreats(run, 0);
    assert.ok(touch('bag'));
    assert.ok(touch('bottle'));
    route.shield = 1;
    assert.equal(touch('bag'), '');
    route.shield = 0;
    touch('net');
    const x = player.x;
    run.update(.3, { dx: 1, dash: true });
    assert.equal(player.x, x);
    run.update(.2, { dx: 1 });
    assert.ok(player.x > x);
    touch('net');
    assert.equal(route.trap, 0);
    touch('cloud');
    assert.equal(route.slow, run.rules.slowTime);
    player.x = 50;
    run.update(.05, { dx: 1 });
    assert.ok(Math.abs(player.x - 50 - .05 * run.rules.speed * run.rules.slowFactor) < .01);
    updateThreats(run, 1);
    assert.equal(route.slow, 0);
});

test('cada sello del jefe reinicia el aviso y la última pluma elimina los chorros', () => {
    const r = new PlatformRun(rules, {});
    r.enter(2);
    r.player.x = r.pads[25].x;
    assert.equal(updateTide(r), false);
    for (const [phase, i] of r.level.boss.seals.entries()) {
        assert.equal(r.tide.phase, phase);
        const jet = r.tide.jets[0];
        assert.ok(jet.warning);
        r.elapsed += 1.25;
        r.player.x = jet.x;
        r.player.y = jet.top + 35;
        assert.ok(updateTide(r));
        r.checkpoint = i;
        r.respawn();
        r.update(.01, {});
        assert.ok(!r.remaining.has(i));
    }
    assert.equal(r.tide, null);
    assert.equal(r.over, false);
    assert.equal(r.fx.events.at(-1).kind, 'win');
});

test('efectos acotados al intento y solo por movimientos aceptados', () => {
    const r = new PlatformRun(rules, {});
    for (let i = 0; i < 40; i++) r.update(1, { jump: true });
    assert.ok(r.fx.events.length <= 16);
    assert.ok(r.fx.events.every(e => r.elapsed - e.time <= 2.1));
    assert.equal(r.fx.events.at(-1).kind, 'jump');
    assert.equal(r.fx.sequence, 40);
    const next = new PlatformRun(rules, {});
    assert.equal(next.fx.events.length, 0);
    next.update(.05, { dash: true });
    next.update(.05, { dash: true });
    assert.equal(next.fx.sequence, 1);
});
