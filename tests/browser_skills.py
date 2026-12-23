"""Comprueba la selección y los controles de habilidad en Chromium."""

from playwright.sync_api import expect


def check_skills(page):
    expect(page.locator(".bird-skill").first).to_be_hidden()
    page.locator("button[data-mode=platforms]").tap()
    page.set_viewport_size({"width": 320, "height": 568})
    expect(page.locator(".bird-skill")).to_have_text(["Salto + dash", "Dash", "Planeo"])
    page.locator('[name="bird"][value="1"]').check()
    page.locator("#play").tap()
    page.wait_for_function("document.body.dataset.state === 'playing'")
    expect(page.locator("#skill-pad")).to_have_text("Dash")
    assert page.locator("#pad").evaluate("""pad => {
        const boxes = Array.from(pad.children, b => b.getBoundingClientRect());
        return boxes.every((rect, i) => rect.width >= 44 && rect.right <= innerWidth &&
            (i === 0 || rect.left > boxes[i - 1].right));
    }""")
    page.evaluate("""() => {
        window.skills = [];
        new MutationObserver(() => window.skills.push(document.body.dataset.skill))
            .observe(document.body, {attributes: true, attributeFilter: ['data-skill']});
    }""")
    page.locator("[data-pad=jump]").tap()
    page.locator("#skill-pad").tap()
    page.wait_for_function("window.skills.includes('spent')")
    page.wait_for_function("document.body.dataset.skill === 'ready'")
    assert "active" in page.evaluate("window.skills")
    page.keyboard.press("Space")
    page.keyboard.press("x")
    page.wait_for_function("window.skills.filter(x => x === 'active').length === 2")
    page.wait_for_function("document.body.dataset.skill === 'ready'")
    page.keyboard.press("x")
    page.wait_for_function("window.skills.filter(x => x === 'active').length === 3")
    page.keyboard.press("Escape")
    page.keyboard.press("m")
    page.locator('[name="bird"][value="2"]').check()
    page.locator("#play").tap()
    page.wait_for_function("document.body.dataset.state === 'playing'")
    page.keyboard.press("Space")
    page.keyboard.press("c")
    expect(page.locator("body")).to_have_attribute("data-skill", "armed")
    expect(page.locator("#skill-pad")).to_have_text("Bajar")
    expect(page.locator("body")).to_have_attribute("data-skill", "active")
    page.locator("#skill-pad").tap()
    expect(page.locator("body")).to_have_attribute("data-skill", "spent")
    page.keyboard.press("Escape")
    page.keyboard.press("m")
    page.locator("button[data-mode=flight]").tap()
    expect(page.locator("#skill-pad")).to_be_hidden()
