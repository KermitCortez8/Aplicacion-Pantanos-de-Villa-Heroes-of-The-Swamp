export const byId = id => document.getElementById(id);
let noticeTimer;

export function notice(message) {
    const banner = byId('notice');
    banner.textContent = message;
    banner.hidden = false;
    clearTimeout(noticeTimer);
    noticeTimer = setTimeout(() => { banner.hidden = true; }, 4000);
}

export function closePanel() {
    document.querySelector('dialog[open]')?.close();
}

export function renderState(state) {
    document.body.dataset.state = state;
    byId('field').hidden = state === 'menu';
    byId('ready').hidden = state !== 'ready';
    byId('best').disabled = state !== 'menu';
    byId('clock').hidden = state === 'menu';
    byId('pause').hidden = state !== 'ready' && state !== 'playing';
}

export function renderCountdown(seconds) {
    byId('ready').querySelector('strong').textContent = Math.ceil(seconds);
}

export function renderSound(enabled) {
    const button = byId('sound');
    button.setAttribute('aria-pressed', String(enabled));
    button.title = enabled ? 'Silenciar' : 'Activar sonido';
    button.querySelector('use').setAttribute('href', enabled ? '#i-sound' : '#i-mute');
}

export function setupFullscreen() {
    const button = byId('screen');
    button.hidden = !document.fullscreenEnabled;
    document.addEventListener('fullscreenchange', () => {
        const active = document.fullscreenElement;
        button.title = active ? 'Salir de pantalla completa' : 'Pantalla completa';
        button.setAttribute('aria-label', button.title);
        button.querySelector('use').setAttribute('href', active ? '#i-reduce' : '#i-expand');
    });
}

export async function toggleFullscreen() {
    try {
        if (document.fullscreenElement) await document.exitFullscreen();
        else await document.documentElement.requestFullscreen();
    } catch {
        notice('Este navegador no permite activar la pantalla completa.');
    }
}
