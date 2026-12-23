import { test } from 'node:test';
import assert from 'node:assert/strict';
import { Records, formatTime } from '#game/records';

function memory(initial = {}) {
    return { getItem: key => initial[key], setItem: (key, value) => { initial[key] = value; } };
}

test('lee el formato de 2024 y limita la clasificación a cinco puestos', () => {
    const storage = memory({ scores: '[{"name":"ANA","score":14},null]', record: '65' });
    const saved = new Records(storage);
    assert.equal(formatTime(saved.record), '01:05.00');
    for (const score of [2, 9, 31, 28, 42, 7]) saved.add('Max', score);
    assert.equal(saved.add('   ', 75), false);
    assert.equal(saved.add('Leo', 9), false);
    assert.deepEqual(new Records(storage).scores.map(row => row.score), [42,31,28,14,9]);
    saved.clear();
    assert.equal(new Records(storage).record, 65);
    assert.deepEqual(new Records(storage).scores, []);
});

test('un registro dañado o un navegador sin almacenamiento no impiden jugar', () => {
    const records = new Records(memory({ record: '-1', scores: 'bad json' }));
    assert.equal(records.record, 0);
    assert.deepEqual(records.scores, []);
    const unavailable = new Records({ setItem() { throw Error('sin espacio'); } });
    assert.equal(unavailable.finish(13), true);
    assert.equal(unavailable.finish(10), false);
    assert.equal(unavailable.persistent, false);
    assert.equal(unavailable.record, 13);
});
