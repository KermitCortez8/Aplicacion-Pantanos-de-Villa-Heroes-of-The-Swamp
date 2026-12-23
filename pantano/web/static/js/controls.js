import { bindPad } from '#game/touch';

const movement = new Set(['arrowup', 'arrowdown', 'arrowleft', 'arrowright', 'w', 'a', 's', 'd']);

/** Keyboard and pointer input in world coordinates, independent of canvas resolution. */
export function createControls(field) {
    const pressed = new Set();
    const actions = {};
    const pad = bindPad(actions, axes);
    const platformMode = () => document.body.dataset.mode === 'platforms';
    let pointer = null;
    let point = null;

    function reset() {
        pressed.clear();
        pad.reset();
        clearActions();
        point = pointer = null;
    }

    function active() {
        return !field.hidden && !document.querySelector('dialog[open]');
    }

    function clearActions() {
        actions.jump = actions.skill = actions.dash = false;
        actions.aim = actions.skillDirection = null;
    }

    window.addEventListener('keydown', event => {
        if (event.ctrlKey || event.altKey || event.metaKey || !active()) return;
        const key = event.key.toLowerCase();
        const kind = document.body.dataset.ability;
        const jump = platformMode() && (key === ' ' ||
            (kind !== 'leap' && ['arrowup', 'w'].includes(key)));
        const dash = key === 'shift' && (!platformMode() || kind === 'leap');
        const skill = platformMode() && ((kind === 'dash' && key === 'x') ||
            (kind === 'glide' && key === 'c'));
        if (!movement.has(key) && !jump && !skill && !dash) return;
        event.preventDefault();
        if (!event.repeat && !pressed.has(key) && document.body.dataset.state === 'playing') {
            if (jump) actions.jump = true;
            if (skill) {
                actions.skill = true;
                actions.skillDirection = axes().x;
            }
            if (dash) {
                actions.dash = true;
                const vector = axes();
                if (vector.x || vector.y) actions.aim = vector;
            }
        }
        pressed.add(key);
        if (movement.has(key)) point = null;
    });
    window.addEventListener('keyup', event => pressed.delete(event.key.toLowerCase()));

    function track(event) {
        if (event.pointerId !== pointer) return;
        const rect = field.getBoundingClientRect();
        point = {
            x: (event.clientX - rect.left) / rect.width,
            y: (event.clientY - rect.top) / rect.height,
        };
    }

    field.addEventListener('pointerdown', event => {
        if (pointer !== null || event.button !== 0 || !active()) return;
        if (platformMode()) {
            actions.jump = document.body.dataset.state === 'playing';
            return;
        }
        pointer = event.pointerId;
        field.setPointerCapture(pointer);
        track(event);
    });
    field.addEventListener('pointermove', track);
    field.addEventListener('lostpointercapture', event => {
        if (pointer === event.pointerId) point = pointer = null;
    });

    const held = (arrow, key) => Number(pressed.has(arrow) || pressed.has(key) || pad.held(key));
    function axes() {
        return { x: held('arrowright', 'd') - held('arrowleft', 'a'),
            y: held('arrowdown', 's') - held('arrowup', 'w') };
    }

    function read(size) {
        const { x: dx, y: dy } = axes();
        const input = {
            ...actions,
            dx, dy,
            target: point && { x: point.x * size.width, y: point.y * size.height },
        };
        clearActions();
        return input;
    }

    return { reset, read, preview: pad.preview };
}
