"""Gestos y teclas de las maniobras en la página real."""

from playwright.sync_api import expect


def swipe(page, selector, dx, dy):
    box = page.locator(selector).bounding_box()
    x, y = box["x"] + box["width"] / 2, box["y"] + box["height"] / 2
    session = page.context.new_cdp_session(page)
    try:
        for kind, px, py in [("touchStart", x, y), ("touchMove", x + dx, y + dy)]:
            session.send("Input.dispatchTouchEvent", {
                "type": kind, "touchPoints": [{"x": px, "y": py, "id": 1}],
            })
        expect(page.locator("#aim")).to_be_visible()
        session.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})
    finally:
        session.detach()


def check_dash(page):
    page.locator('button[data-mode="platforms"]').tap()
    expect(page.locator("#sound")).to_have_attribute("aria-pressed", "false")
    page.locator("#sound").tap()
    page.locator('[name="bird"][value="0"]').check()
    page.locator("#play").tap()
    page.wait_for_function("document.body.dataset.state === 'playing'")
    expect(page.locator("#skill-pad")).to_have_text("Dash")
    expect(page.locator("#skill-name")).to_have_text("Doble salto")
    rect = page.locator("#skill-pad").bounding_box()
    x, y = rect["x"] + rect["width"] / 2, rect["y"] + rect["height"] / 2
    page.mouse.move(x, y)
    page.mouse.down()
    page.mouse.move(x + 46, y - 50, steps=4)
    expect(page.locator("#aim")).to_be_visible()
    page.mouse.move(x, y)
    page.mouse.up()
    expect(page.locator("#aim")).to_be_hidden()
    page.wait_for_timeout(100)
    expect(page.locator("body")).to_have_attribute("data-dash", "ready")
    swipe(page, "#skill-pad", 35, -65)
    page.wait_for_function("document.body.dataset.dash === 'spent'")
    page.wait_for_function("window.cues.some(t => Math.abs(t - .69) < .001)")
    page.keyboard.press("Space")
    page.wait_for_function("document.body.dataset.skill === 'spent'")
    page.wait_for_function("window.cues.some(t => Math.abs(t - .59) < .001)")
    page.wait_for_function("document.body.dataset.dash === 'ready'")
    page.keyboard.press("Escape")
    page.keyboard.press("m")
    page.locator('button[data-mode="flight"]').tap()
    page.locator("#play").tap()
    page.wait_for_function("document.body.dataset.state === 'playing'")
    expect(page.locator("#dash-action")).to_be_visible()
    swipe(page, "#dash-action", -60, -40)
    page.wait_for_function("document.body.dataset.dash === 'spent'")
    page.keyboard.press("Escape")
    expect(page.locator("#paused")).to_be_visible()
    page.keyboard.press("m")
