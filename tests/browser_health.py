"""Derrota y reintento mediante controles reales, con sonido activado."""

from playwright.sync_api import expect


def check_health(page):
    expect(page.locator("#hearts")).to_be_hidden()
    page.locator("button[data-mode=platforms]").tap()
    record = page.locator("#record").text_content()
    page.set_viewport_size({"width": 320, "height": 690})
    page.locator("#play").tap()
    page.wait_for_function("document.body.dataset.state === 'playing'")
    hearts = page.locator("#hearts")
    expect(hearts).to_have_attribute("data-lives", "3")
    assert page.evaluate("""() => document.querySelector('#clock').getBoundingClientRect().right
        < document.querySelector('.actions').getBoundingClientRect().left""")
    page.evaluate("window.cues.length = 0")
    page.keyboard.down("ArrowRight")
    try:
        for count in (2, 1, 0):
            expect(hearts).to_have_attribute("data-lives", str(count))
            expect(hearts.locator(".empty")).to_have_count(3 - count)
    finally:
        page.keyboard.up("ArrowRight")
    expect(page.locator("#over-title")).to_have_text("Fin de partida")
    expect(page.locator("#entry")).to_be_hidden()
    expect(page.locator("#over .victory")).to_be_hidden()
    expect(page.locator("#over .broken-heart")).to_be_visible()
    expect(page.locator("#record")).to_have_text(record)
    assert page.evaluate("document.querySelector('#music').paused")
    assert page.evaluate("window.cues.map(t => Math.round(t * 1000))") == [640, 640, 640, 1650]
    page.locator('#over [data-action=start]').tap()
    expect(hearts).to_have_attribute("data-lives", "3")
    expect(page.locator("#time")).to_have_text("00:00.00")
    page.wait_for_function("!document.querySelector('#music').paused")
    page.keyboard.press("Escape")
    page.keyboard.press("m")
    expect(page.locator("#record")).to_have_text(record)
    page.keyboard.press("l")
    expect(page.locator("#ranking li")).to_have_count(1)
    expect(page.locator("#ranking li")).to_contain_text("Villa")
