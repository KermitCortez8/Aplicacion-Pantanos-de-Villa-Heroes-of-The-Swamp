# 000 · Registro de la revisión inicial

**Fecha** 15 de diciembre de 2026 · [Especificación](spec.md) · [Plan de verificación](plan.md)

Estas tareas registran cómo se estableció la referencia del proyecto existente. Las nuevas funcionalidades se desglosan en su propia entrega.

## Alcance y estructura

- [x] T001 Revisar los principios de `specify/.specify/memory/constitution.md` y delimitar la base frente a `specify/specs/001-portada-audio/spec.md`.
- [x] T002 Registrar `specify/specs/000-base-proyecto/spec.md` como referencia en el índice y seleccionar su carpeta en `specify/.specify/feature.json`.

## Revisión por recorrido

- [x] T003 [HU01] Contrastar la navegación y las fuentes con `pantano/web/templates/landing.html`, `pantano/web/templates/components/gallery.html` y `pantano/web/static/photos/creditos.json`.
- [x] T004 [HU02] Cotejar los personajes y las reglas de `pantano/assets/juego.json` con `pantano/web/static/js/flight.js` y `pantano/desktop/flight.py`.
- [x] T005 [HU03] Revisar las transiciones de `pantano/web/static/js/session.js`, `pantano/web/static/js/music.js`, `pantano/desktop/game.py` y `pantano/desktop/music.py`.
- [x] T006 [HU04] Identificar las reglas de clasificación y guardado en `pantano/web/static/js/records.js` y `pantano/desktop/records.py`.
- [x] T007 [HU05] Contrastar rutas, exportación y dependencias con `app.py`, `pantano/web/pages.py`, `pantano/web/export.py`, `requirements.txt`, `requirements-dev.txt` y `package.json`.

## Verificación

- [x] T008 Repetir las pruebas de `tests/game.test.js`, `tests/test_web.py` y `tests/test_desktop.py`. Ejecutar el recorrido de `tests/browser_flow.py`.
- [x] T009 Revisar la cobertura de `specify/specs/000-base-proyecto/checklists/requirements.md` y los accesos desde `README.md` y `specify/README.md`.
