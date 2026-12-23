import { createControls } from '#game/controls';
import { setupModes } from '#game/modes';
import { Music } from '#game/music';
import { Records } from '#game/records';
import { Scene, portraits } from '#game/scene';
import { createSession } from '#game/session';
import { bindActions, createPicker } from '#game/menu';
import { createScoreboard } from '#game/scoreboard';
import { byId, notice, renderSound, setupFullscreen, toggleFullscreen } from '#game/view';

function localRecords(fastest = false) {
    try {
        return new Records(window.localStorage, fastest);
    } catch {
        return new Records(null, fastest);
    }
}

const records = localRecords();
const picker = createPicker(records);
const scoreboard = createScoreboard(records);
const music = new Music(byId('music'), records.read('sound', true) !== false, () => {
    notice('No se pudo iniciar la música. Puedes seguir jugando.');
});
const field = byId('field');
const rules = JSON.parse(byId('rules').textContent);
const images = { atlas: byId('atlas') };
for (const type of rules.hazards) images[type.id] = byId(type.id);
for (const id of ['islote', 'pluma', 'meta', 'aceite', 'red', 'nube', 'derrame', 'sierra', 'juncos', 'nubes']) images[id] = byId(id);
const session = createSession({
    createRun: setupModes(scoreboard, records, localRecords(true)),
    rules,
    controls: createControls(field),
    scene: new Scene(field, images),
    music,
    picker,
    scoreboard,
});

bindActions(session, picker, scoreboard, {
    sound() {
        music.toggle();
        records.write('sound', music.enabled);
        renderSound(music.enabled);
    },
    screen: toggleFullscreen,
});
renderSound(music.enabled);
setupFullscreen();

try {
    await Promise.all(Object.values(images).map(image => image.decode()));
    portraits(images.atlas);
    byId('play').disabled = false;
    if (document.body.dataset.about === 'yes' || location.hash === '#guia') {
        byId('guide').showModal();
    }
} catch {
    byId('play').querySelector('span').textContent = 'Error';
    notice('No se pudo cargar el arte del juego. Vuelve a abrirlo o recarga la página.');
}
