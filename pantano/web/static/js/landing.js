const scenery = document.querySelector('.scenery');
document.documentElement.style.setProperty('--vista', 'url("' + scenery.src + '")');

const gallery = document.querySelector('.gallery');
const photos = [...gallery.querySelectorAll('figure')];
const controls = gallery.querySelector('.photo-controls');
let current = 0;

function showPhoto(index) {
    current = (index + photos.length) % photos.length;
    photos.forEach((photo, i) => { photo.hidden = i !== current; });
    document.getElementById('position').textContent = (current + 1) + ' / ' + photos.length;
}

if (photos.length > 1) {
    showPhoto(0);
    controls.hidden = false;
    for (const button of controls.querySelectorAll('button')) {
        button.addEventListener('click', () => showPhoto(current + Number(button.dataset.step)));
    }
}

const toggle = document.getElementById('nav-toggle');
const nav = document.getElementById('navigation');
const compact = matchMedia('(max-width: 760px)');

function setMenu(open) {
    toggle.hidden = !compact.matches;
    toggle.setAttribute('aria-expanded', String(open));
    toggle.querySelector('use').setAttribute('href', open ? '#i-close' : '#i-menu');
    nav.hidden = compact.matches && !open;
}

setMenu(false);
compact.addEventListener('change', () => setMenu(false));
toggle.addEventListener('click', () => setMenu(nav.hidden));
document.addEventListener('click', event => {
    if (!toggle.contains(event.target)) setMenu(false);
});
document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && compact.matches && !nav.hidden) {
        setMenu(false);
        toggle.focus();
    }
});
