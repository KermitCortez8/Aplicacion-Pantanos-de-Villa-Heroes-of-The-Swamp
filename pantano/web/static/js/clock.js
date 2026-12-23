import { formatTime, scoreTime } from '#game/records';
import { byId } from '#game/view';

// Los hitos se leen del mismo catálogo que usa la simulación.
export function stageAt(elapsed, rules) {
    const seconds = scoreTime(elapsed);
    let level = 1;
    let start = 0;
    let end = rules.rampSeconds;
    for (const type of rules.hazards) {
        if (type.at <= start) continue;
        if (type.at > seconds) {
            end = type.at;
            break;
        }
        start = type.at;
        level++;
    }
    const progress = end > start ? Math.min(1, (seconds - start) / (end - start)) : 1;
    return { level, progress };
}

function digit(character, index, text) {
    const span = document.createElement('span');
    if (character === '.' || character === ':') span.classList.add('separator');
    if (index >= text.length - 3) span.classList.add('fraction');
    return span;
}

export function renderTime(elapsed, rules, stage) {
    const clock = byId('time');
    const text = formatTime(elapsed);
    if (clock.children.length !== text.length) {
        clock.replaceChildren(...Array.from(text).map(digit));
    }
    for (let i = 0; i < text.length; i++) {
        const cell = clock.children[i];
        if (cell.textContent !== text[i]) cell.textContent = text[i];
    }
    const { level, progress } = stage ?? stageAt(elapsed, rules);
    const label = 'Nivel ' + level;
    if (byId('level').textContent !== label) byId('level').textContent = label;
    byId('progress').style.transform = 'scaleX(' + progress + ')';
}
