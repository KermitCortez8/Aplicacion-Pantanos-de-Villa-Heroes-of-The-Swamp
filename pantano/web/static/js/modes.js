import { Flight } from '#game/flight';
import { PlatformRun } from '#game/platforms';
import { byId } from '#game/view';

export function setupModes(scoreboard, flightRecords, routeRecords) {
    const buttons = document.querySelectorAll('button[data-mode]');
    const field = byId('field');
    const flightLabel = field.getAttribute('aria-label');
    const touch = matchMedia('(any-pointer: coarse), (max-width: 700px)');
    let platforms;

    function hint() {
        for (const label of document.querySelectorAll('.bird-skill')) {
            label.textContent = touch.matches ? label.dataset.touch : label.dataset.key;
        }
        const bird = document.querySelector('[name=bird]:checked').value;
        const keys = [
            'Doble salto con Espacio · Dash con Mayús + dirección',
            'Salta con Espacio y pulsa X para acelerar en horizontal.',
            'Salta y pulsa C para planear. Repite C para bajar.',
        ];
        const gestures = [
            'Toca Saltar dos veces o desliza Dash en cualquier dirección.',
            'Toca Dash en el aire para avanzar en horizontal.',
            'Toca Planeo al saltar y Bajar para aterrizar.',
        ];
        const flight = touch.matches ? 'Arrastra para volar y desliza Dash para esquivar.'
            : 'Vuela con las flechas · Dash con Mayús + dirección';
        const action = platforms ? (touch.matches ? gestures : keys)[bird] : flight;
        byId('move').textContent = action;
        byId('reminder').textContent = action;
    }

    touch.addEventListener('change', hint);
    byId('menu').addEventListener('preview', hint);

    function select(mode) {
        if (document.body.dataset.state !== 'menu') return;
        platforms = mode === 'platforms';
        document.body.dataset.mode = mode;
        for (const button of buttons) {
            button.setAttribute('aria-pressed', String(button.dataset.mode === mode));
        }
        byId('goal').textContent = platforms ? 'Reúne las plumas y alcanza las tres banderas.'
            : 'Esquiva los residuos el mayor tiempo posible.';
        hint();
        scoreboard.select(platforms ? routeRecords : flightRecords);
        field.setAttribute('aria-label', platforms
            ? 'Plataformas. Muévete con las flechas y salta con Espacio. Elige la habilidad indicada en tu tarjeta.' : flightLabel);
    }

    for (const button of buttons) {
        button.addEventListener('click', () => select(button.dataset.mode));
    }
    select(location.hash === '#plataformas' ? 'platforms' : 'flight');
    return (rules, size, bird) => {
        const kind = platforms ? rules.birds[bird].skill.id : 'flight';
        const tips = {
            flight: touch.matches ? 'Desliza Dash para esquivar' : 'Mayús + dirección para esquivar',
            leap: touch.matches ? 'Toca Saltar dos veces o desliza Dash' : 'Doble salto con Espacio · Dash con Mayús',
            dash: touch.matches ? 'Toca Dash para avanzar en horizontal' : 'Salta con Espacio y acelera con X',
            glide: touch.matches ? 'Toca Planeo al caer' : 'Pulsa C · Planea al descender',
        };
        byId('ready').querySelector('span').textContent = tips[kind];
        document.body.dataset.ability = kind;
        document.body.dataset.dash = '';
        document.body.dataset.skill = '';
        byId('skill-pad').dataset.pad = kind === 'leap' ? 'dash' : 'skill';
        return platforms ? new PlatformRun(rules, size, bird) : new Flight(rules, size);
    };
}
