"""Prueba del cronómetro durante un vuelo real y al interrumpirlo."""

import re

from playwright.sync_api import expect


def check_clock_pause(page):
    clock = page.get_by_role("timer")
    expect(clock).to_have_text(re.compile(r"00:00\.(?!00)\d{2}"))
    page.keyboard.press("Escape")
    expect(page.locator("#paused")).to_be_visible()
    frozen = page.locator("#time").text_content()
    expect(page.locator("#paused-time")).to_have_text(frozen)
    page.wait_for_timeout(200)
    expect(page.locator("#time")).to_have_text(frozen)
    page.locator('[data-action="resume"]').tap()
    expect(page.locator("#ready")).to_be_visible()
    expect(clock).to_have_text(frozen)
