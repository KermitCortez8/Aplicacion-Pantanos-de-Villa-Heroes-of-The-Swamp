# Comprobar la organización · 002

Ejecutar desde la carpeta que contiene [app.py](../../../app.py), con el [entorno de desarrollo](../../../README.md) y Chromium instalados.

## CE01 · Espacio de especificaciones

```powershell
.\.venv\Scripts\python.exe specify\check.py
$env:SPECIFY_INIT_DIR = (Resolve-Path .\specify).Path
.\.venv\Scripts\specify.exe integration status
.\.venv\Scripts\python.exe specify\.specify\scripts\python\create_new_feature.py --json --dry-run --short-name comprobar-estructura "Comprobar estructura"
```

El [índice](../../README.md) enlaza la constitución y cada entrega. La comprobación ejecuta el verificador de Spec Kit sobre las entregas y revisa los enlaces locales de la documentación. La integración debe indicar que está disponible. Al terminar la 002 la simulación propuso `specify/specs/003-comprobar-estructura/` sin crearla. El prefijo aumentará cuando existan más entregas.

## CE02 a CE04 · Juego y aislamiento

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
node --test tests/game.test.js
.\.venv\Scripts\python.exe app.py --exportar
.\.venv\Scripts\python.exe -m tests.browser_flow
```

- **CE02** Abrir los archivos de `dist/` con doble clic. La entrega 004 cambió su ubicación. El recorrido automatizado comprueba fotos, navegación y reintentos desde el servidor y sin red. Ejecutar `.\.venv\Scripts\python.exe app.py --escritorio` para consultar la marca personal.
- **CE03** Desde [la base](../000-base-proyecto/spec.md#arquitectura) localizar el intervalo en [juego.json](../../../pantano/assets/juego.json), la [galería](../../../pantano/web/templates/components/gallery.html), el [guardado](../../../pantano/desktop/records.py) y las [pruebas](../../../tests/).
- **CE04** [test_web.py](../../../tests/test_web.py) comprueba que el servidor responde 404 al pedir archivos privados. [test_desktop.py](../../../tests/test_desktop.py) usa marcas temporales y prueba la primera escritura y los fallos de guardado.

## Evidencia de la migración

Las huellas SHA-256 de los HTML regenerados y del récord trasladado coincidieron con las anteriores. Se compararon los píxeles del menú, ayuda, preparación, vuelo, pausa y fin de partida en una pantalla virtual de Pygame. Las seis vistas coincidieron.

Las pruebas de navegador usan un perfil independiente. Las pruebas de escritorio usan dispositivos simulados. La verificación de enlaces se limita a los destinos internos de Markdown y a las anclas explícitas de la documentación.
