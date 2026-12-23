"""Recorre el juego por teclado sin esperar tiempo real ni modificar el modelo."""

from playwright.sync_api import expect


def check_platforms(page):
    page.keyboard.press("Escape")
    page.keyboard.press("m")
    previous = page.locator("#record").inner_text()
    page.locator("button[data-mode=platforms]").tap()
    expect(page.locator("#record")).to_have_text("--:--.--")
    page.keyboard.press("i")
    expect(page.locator(".platform-help")).to_be_visible()
    page.keyboard.press("Escape")
    page.evaluate("""() => {
        window.cues = [];
        const start = AudioBufferSourceNode.prototype.start;
        AudioBufferSourceNode.prototype.start = function(...args) {
            window.cues.push(this.buffer.duration);
            return start.apply(this, args);
        };
    }""")
    page.locator("#play").tap()
    page.wait_for_function("document.body.dataset.state === 'playing'")
    expect(page.locator("#pad")).to_be_visible()
    expect(page.locator("#feathers")).to_have_text("0/8")
    page.keyboard.press("Escape")
    page.set_viewport_size({"width": 960, "height": 600})
    # Controlamos solo el reloj de animación durante el recorrido por teclado.
    result = page.evaluate("""() => {
        const oldFrame = window.requestAnimationFrame;
        const oldCancel = window.cancelAnimationFrame;
        let next, now = performance.now();
        window.requestAnimationFrame = cb => { next = cb; return 1; };
        window.cancelAnimationFrame = () => { next = null; };
        const advance = ms => {
            while (ms > 0 && next) {
                const step = Math.min(50, ms);
                next(now += step);
                ms -= step;
            }
        };
        const key = (type, key) => window.dispatchEvent(new KeyboardEvent(type, {key}));
        const course = JSON.parse(document.querySelector('#rules').textContent).platforms;
        const route = [];
        try {
            document.querySelector('[data-action=resume]').click();
            advance(1250);
            for (const level of course.levels) {
                route.push(document.querySelector('#route-name').textContent);
                const centers = level.pads.map(([x, y, w]) => x + w / 2);
                for (let i = 1; i < centers.length; i++) {
                    key('keydown', 'ArrowRight');
                    key('keydown', ' ');
                    key('keyup', ' ');
                    advance(1000 * (centers[i] - centers[i - 1]) / course.speed);
                    key('keyup', 'ArrowRight');
                    advance(600);
                }
            }
        } finally {
            window.requestAnimationFrame = oldFrame;
            window.cancelAnimationFrame = oldCancel;
        }
        return [route, document.body.dataset.state];
    }""")
    assert result == [["La orilla", "El totoral", "El mirador"], "over"], result
    assert page.evaluate("window.cues.length === 0")
    expect(page.locator("#over-title")).to_have_text("¡Ruta completada!")
    page.locator("#name").fill("Villa")
    page.keyboard.press("Enter")
    page.keyboard.press("r")
    expect(page.locator("#time")).to_have_text("00:00.00")
    expect(page.locator("#level")).to_have_text("Nivel 1")
    page.keyboard.press("Escape")
    page.keyboard.press("m")
    page.keyboard.press("l")
    expect(page.locator("#ranking li")).to_contain_text("Villa")
    page.keyboard.press("Escape")
    page.locator("button[data-mode=flight]").click()
    expect(page.locator("#record")).to_have_text(previous)
