"""Entradas por modo, ayuda contextual y espacio disponible en el selector."""

from playwright.sync_api import expect


def check_picker(browser, url, offline):
    context = browser.new_context(offline=offline, reduced_motion="reduce")
    try:
        page = context.new_page()
        page.goto(url)
        page.locator('article a[href$="#plataformas"]').click()
        expect(page.locator("#play")).to_be_enabled()
        expect(page.locator('button[data-mode=platforms]')).to_have_attribute("aria-pressed", "true")
        expect(page.locator(".bird-skill")).to_have_text(["Salto + dash", "Dash · X", "Planeo · C"])
        expect(page.locator("#move")).to_contain_text("Mayús")
        page.keyboard.press("ArrowRight")
        expect(page.locator(".showcase > div:visible")).to_have_text("Pato")
        expect(page.locator("#move")).to_contain_text("pulsa X")
        page.keyboard.press("ArrowRight")
        expect(page.locator("#move")).to_contain_text("pulsa C")
        expect(page.locator(".showcase > div:visible")).to_have_text("Pelícano peruano")
        page.evaluate("document.fonts.ready")
        for width, height in [(1280, 720), (844, 390), (568, 320), (390, 844), (320, 568)]:
            page.set_viewport_size({"width": width, "height": height})
            assert page.evaluate("""() => {
                const rect = sel => document.querySelector(sel).getBoundingClientRect();
                return document.documentElement.scrollWidth <= innerWidth &&
                    rect('.selection').top >= rect('header').bottom &&
                    rect('#play').bottom <= innerHeight &&
                    rect('.selection').bottom <= rect('footer').top;
            }"""), (width, height)
        expect(page.locator("#move")).to_contain_text("Toca Planeo")
        page.locator("button[data-mode=flight]").click()
        expect(page.locator("#move")).to_contain_text("Arrastra")
        expect(page.locator("#goal")).to_contain_text("residuos")
        assert page.locator("#music").evaluate("a => a.paused && !a.currentTime")
    finally:
        context.close()
