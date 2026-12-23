# Tareas · Portada y audio

## Preparación

- [x] T001 Inicializar GitHub Spec Kit con integración para Codex y scripts de Python en `specify/.specify/`.
- [x] T002 Definir alcance, historias y contratos en `spec.md` y `plan.md`.

## HU1 · Entrada al humedal (P1)

- [x] T003 [HU1] Verificar fotos, licencias y referencias en `pantano/web/static/photos/creditos.json` y `research.md` (RF02).
- [x] T004 [HU1] Comprobar rutas en `tests/test_web.py` y separar páginas y componentes en `pantano/web/pages.py` y `pantano/web/templates/` (RF01).
- [x] T005 [HU1] Implementar portada, galería manual y navegación en `pantano/web/templates/landing.html`, `pantano/web/static/css/landing.css` y `pantano/web/static/js/landing.js` (RF01–02).

## HU2 · Música por intento (P1)

- [x] T006 [HU2] Probar reinicio, pausa, silencio y rechazo en `tests/game.test.js`, `tests/browser_flow.py` y `tests/test_desktop.py` (RF03–04).
- [x] T007 [HU2] Integrar `pantano/web/static/js/music.js` y separar controles del ciclo en `pantano/web/static/js/main.js` (RF03–04).
- [x] T008 [HU2] Aplicar el contrato de música en `pantano/desktop/game.py` (RF03–04).

## HU3 · Acceso y verificación (P2)

- [x] T009 [HU3] Generar y recorrer `Inicio.html` y `Jugar.html` sin servidor (RF06).
- [x] T010 [HU3] Comprobar anchos, foco, movimiento reducido, teclado y toque con el recorrido de `quickstart.md` (RF05).
- [x] T011 [HU3] Verificar pruebas, accesos antiguos y guía de uso en `README.md` (RF06).

HU1 y HU2 se pueden probar por separado. HU3 integra las dos historias. Para cerrar la entrega se cotejan los resultados CE01–CE04 con la guía de pruebas.
