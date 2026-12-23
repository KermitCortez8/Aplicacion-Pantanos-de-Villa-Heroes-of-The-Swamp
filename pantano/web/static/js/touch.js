import { gesture } from '#game/aim';

export function bindPad(actions, axes) {
    const touches = new Map();
    const arrow = document.getElementById('aim');
    let drag = null;
    let preview = null;

    function finish(event) {
        touches.delete(event.pointerId);
        if (event.pointerId !== drag?.id) return;
        drag = preview = null;
        arrow.hidden = true;
    }

    function aim(event) {
        return gesture(event.clientX - drag.x, event.clientY - drag.y);
    }

    for (const button of document.querySelectorAll('[data-pad]')) {
        button.addEventListener('pointerdown', event => {
            if (document.body.dataset.state !== 'playing' || event.button !== 0) return;
            event.preventDefault();
            button.setPointerCapture(event.pointerId);
            const action = button.dataset.pad;
            if (action === 'dash') {
                drag ??= { id: event.pointerId, x: event.clientX, y: event.clientY, moved: false };
            } else if (action === 'jump') actions.jump = true;
            else if (action === 'skill') {
                actions.skill = true;
                actions.skillDirection = axes().x;
            } else touches.set(event.pointerId, action);
        });
        button.addEventListener('pointermove', event => {
            if (drag?.id !== event.pointerId) return;
            preview = aim(event);
            arrow.hidden = !preview;
            if (!preview) return;
            drag.moved = true;
            const rect = button.getBoundingClientRect();
            arrow.style.left = rect.left + rect.width / 2 + 'px';
            arrow.style.top = rect.top - 36 + 'px';
            const angle = Math.atan2(preview.y, preview.x);
            arrow.style.transform = 'translate(-50%,-50%) rotate(' + angle + 'rad)';
        });
        button.addEventListener('pointerup', event => {
            if (drag?.id !== event.pointerId || document.body.dataset.state !== 'playing') return;
            const vector = aim(event);
            if (!vector && drag.moved) return;
            actions.dash = true;
            actions.aim = vector ?? axes();
        });
        for (const type of ['pointerup', 'pointercancel', 'lostpointercapture']) {
            button.addEventListener(type, finish);
        }
    }
    return {
        held: key => [...touches.values()].includes(key),
        preview: () => preview,
        reset() { touches.clear(); drag = preview = null; arrow.hidden = true; },
    };
}
