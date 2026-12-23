import { byId, closePanel } from '#game/view';

export function createPicker(records) {
    const choices = [...document.querySelectorAll('[name="bird"]')];
    const saved = records.read('bird', 0);
    let index = Number.isInteger(saved) && choices[saved] ? saved : 0;
    choices[index].checked = true;
    const previews = document.querySelectorAll('.showcase > div');

    function preview() {
        previews.forEach((card, i) => { card.hidden = i !== index; });
        choices[index].dispatchEvent(new Event('preview', { bubbles: true }));
    }

    preview();

    function select(next) {
        index = next;
        choices[index].checked = true;
        records.write('bird', index);
        preview();
    }

    choices.forEach((radio, i) => radio.addEventListener('change', () => select(i)));

    function navigate(event, key) {
        if (key === 'c') choices[index].focus();
        if (!key.startsWith('arrow') || event.target.matches('[name="bird"]')) return;
        event.preventDefault();
        const step = ['arrowright', 'arrowdown'].includes(key) ? 1 : -1;
        select((index + step + choices.length) % choices.length);
        choices[index].focus();
    }

    return { get index() { return index; }, navigate };
}

function bindShortcuts(session, picker, openPanel) {
    const { start, resume, menu, pause } = session;
    const focusName = () => { if (!byId('entry').hidden) byId('name').focus(); };
    const shortcuts = {
        menu: { p: start, i: () => openPanel('help'), l: () => openPanel('scores') },
        over: { r: start, n: focusName, m: menu, q: menu },
        paused: { p: resume, m: menu },
    };

    window.addEventListener('keydown', event => {
        if (event.repeat || event.ctrlKey || event.altKey || event.metaKey) return;
        if (event.target === byId('name')) return;
        const key = event.key.toLowerCase();
        const state = session.state;
        if (state === 'menu') {
            if (document.querySelector('dialog[open]')) return;
            if (key === 'enter' && !event.target.closest('button, a')) return start();
            picker.navigate(event, key);
        }
        if (state === 'playing' || state === 'ready') {
            if (key !== 'escape' && key !== 'p') return;
            event.preventDefault();
            return pause();
        }
        shortcuts[state]?.[key]?.();
    });
}

export function bindActions(session, picker, scoreboard, toolbar) {
    const { start, pause, resume, menu, resize } = session;
    const actions = {
        start, pause, resume, menu, close: closePanel, ...toolbar,
        clear: scoreboard.confirmClear, cancel: scoreboard.render, delete: scoreboard.clear,
    };
    function openPanel(id) {
        if (id === 'scores') scoreboard.render();
        byId(id).showModal();
    }

    bindShortcuts(session, picker, openPanel);
    window.addEventListener('blur', pause);
    window.addEventListener('resize', resize);
    document.addEventListener('visibilitychange', () => { if (document.hidden) pause(); });
    byId('paused').addEventListener('cancel', event => { event.preventDefault(); resume(); });
    byId('over').addEventListener('cancel', event => { event.preventDefault(); menu(); });
    document.addEventListener('click', event => {
        const button = event.target.closest('button');
        if (button?.dataset.open) openPanel(button.dataset.open);
        if (button?.dataset.action) actions[button.dataset.action]();
    });
}
