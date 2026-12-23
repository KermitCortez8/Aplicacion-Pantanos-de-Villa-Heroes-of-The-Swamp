"""Comprobaciones de navegador sobre Flask y los HTML exportados sin conexión."""

from contextlib import contextmanager
from threading import Thread

from playwright.sync_api import sync_playwright
from werkzeug.serving import make_server

from pantano.web import create_app
from pantano.web.export import DIST
from .browser_dash import check_dash
from .browser_health import check_health
from .browser_menu import check_picker
from .browser_platforms import check_platforms
from .browser_skills import check_skills
from .browser_pages import check_landing, check_music


@contextmanager
def local_server():
    server = make_server("127.0.0.1", 0, create_app(), threaded=True)
    thread = Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{server.server_port}/"
    finally:
        server.shutdown()
        thread.join()
        server.server_close()


def main():
    with local_server() as url, sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        for address in [url, (DIST / "Inicio.html").as_uri()]:
            local_file = address.startswith("file:")
            check_picker(browser, address, local_file)
            context = browser.new_context(
                has_touch=True, reduced_motion="reduce", offline=local_file
            )
            page = context.new_page()
            page.set_default_timeout(10000)
            errors = []
            page.on("pageerror", lambda error: errors.append(str(error)[:240]))
            # El primer obstáculo irá hacia el centro en cualquier pantalla.
            page.add_init_script("Math.random = () => 0.21")
            check_landing(page, address)
            check_music(page)
            check_platforms(page)
            check_skills(page)
            check_dash(page)
            check_health(page)
            assert not errors, errors
            context.close()
        browser.close()


if __name__ == "__main__":
    main()
