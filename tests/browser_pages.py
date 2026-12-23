"""Escenarios compartidos por la web servida y los dos HTML portátiles."""

from playwright.sync_api import expect

from .browser_clock import check_clock_pause


def check_landing(page, url):
    page.goto(url)
    page.evaluate("() => document.fonts.ready")
    expect(page.locator("audio")).to_have_count(0)
    for width in [320, 390, 768, 1440]:
        page.set_viewport_size({"width": width, "height": 820})
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        assert page.locator(".flock .heron").evaluate(
            "e => getComputedStyle(e).backgroundImage !== 'none'"
        )
    expect(page.locator("figure:visible")).to_have_count(1)
    for author in ["Techylm", "Josue Hermoza", "DamarisTS"]:
        expect(page.locator("figure:visible")).to_contain_text(author)
        photo = page.locator("figure:visible img")
        photo.scroll_into_view_if_needed()
        photo.evaluate("img => img.decode()")
        page.get_by_role("button", name="Foto siguiente").press("Enter")
    expect(page.locator("figure:visible")).to_contain_text("Techylm")
    page.set_viewport_size({"width": 390, "height": 844})
    page.locator("#nav-toggle").tap()
    page.locator("nav .guide").tap()
    expect(page.locator("#guide")).to_be_visible()
    page.keyboard.press("Escape")
    page.locator("footer a").press("Enter")
    expect(page.locator(".hero")).to_be_visible()
    page.locator(".hero .play").tap()
    expect(page.locator("#play")).to_be_enabled()
    page.keyboard.press("ArrowRight")
    expect(page.locator('[name="bird"][value="1"]')).to_be_checked()
    page.keyboard.press("i")
    expect(page.locator("#help")).to_be_visible()
    page.keyboard.press("Escape")


def check_music(page):
    page.evaluate("""() => {
        const audio = document.getElementById('music');
        window.positions = [];
        audio.addEventListener('playing', () => window.positions.push(audio.currentTime));
    }""")
    page.locator("#play").tap()
    page.wait_for_function("document.querySelector('audio').currentTime > 0.5")
    page.keyboard.press("Escape")
    expect(page.locator("#paused")).to_be_visible()
    audio = page.locator("audio")
    paused_at = audio.evaluate("a => a.currentTime")
    assert audio.evaluate("a => a.paused")
    page.wait_for_timeout(250)
    assert abs(audio.evaluate("a => a.currentTime") - paused_at) < 0.1
    page.locator('[data-action="resume"]').tap()
    page.wait_for_function("time => document.querySelector('audio').currentTime > time", arg=paused_at)
    check_clock_pause(page)
    expect(page.locator("#over")).to_be_visible(timeout=12000)
    final = page.locator('#final-time').inner_text()
    assert final == page.locator('#time').text_content()
    assert final == page.locator('#record').text_content()
    assert audio.evaluate("a => a.paused && a.currentTime < 0.1")
    page.keyboard.press("n")
    expect(page.locator("#name")).to_be_focused()
    page.locator("#name").fill("Villa")
    page.keyboard.press("Enter")
    expect(page.locator("#entry")).to_be_hidden()
    page.locator('#over [data-action="start"]').tap()
    page.wait_for_function("document.querySelector('audio').currentTime > 0.1")
    expect(page.locator("#time")).to_have_text("00:00.00")
    expect(page.locator("#level")).to_have_text("Nivel 1")
    positions = page.evaluate("window.positions")
    assert positions[0] < 0.3 and positions[-1] < 0.3, positions
    assert any(t >= paused_at - 0.1 for t in positions), positions
    page.locator("#sound").tap()
    page.evaluate("window.dispatchEvent(new Event('blur'))")
    expect(page.locator("#paused")).to_be_visible()
    page.locator('#paused [data-action="menu"]').tap()
    check_scores(page)
    page.locator("#play").tap()
    assert audio.evaluate("a => a.paused && a.currentTime === 0")
    print("Inicio, reanudación y reintento (segundos)", positions)


def check_scores(page):
    record = page.locator("#record").inner_text()
    page.keyboard.press("l")
    expect(page.locator("#ranking li")).to_contain_text("Villa")
    expect(page.locator("#ranking time")).to_have_text(record)
    page.locator("#clear").tap()
    page.locator('[data-action="cancel"]').tap()
    expect(page.locator("#ranking li")).to_have_count(1)
    page.locator("#clear").tap()
    page.locator('[data-action="delete"]').tap()
    expect(page.locator("#ranking li")).to_have_count(0)
    page.keyboard.press("Escape")
    expect(page.locator("#record")).to_have_text(record)
