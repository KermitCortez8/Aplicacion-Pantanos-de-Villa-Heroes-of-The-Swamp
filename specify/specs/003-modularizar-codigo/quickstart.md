# Comprobar la entrega 003

Desde la raíz del juego, con el [entorno de desarrollo](../../../README.md) instalado, ejecutar en PowerShell.

```powershell
npm run check:size
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
npm test
.\.venv\Scripts\python.exe app.py --exportar
.\.venv\Scripts\python.exe -m tests.browser_flow
.\.venv\Scripts\python.exe specify\check.py
```

## Qué comprueba cada paso

- **CE01 y CE02** El [control del tamaño](../../../tests/test_code_size.py) recorre los archivos de código propios. Si uno excede el límite, muestra su ruta y el total de líneas. Las pruebas de frontera usan archivos desechables. El comando de Python incluye el mismo control y se puede ejecutar sin npm.
- **CE03** Las pruebas Python cubren la [entrada de escritorio](../../../tests/test_controls.py), la partida y el servidor. Las de [JavaScript](../../../tests/web/) cubren vuelo, música y clasificación. También pueden ejecutarse con `node --test tests/game.test.js`.
- **CE03** Tras exportar, el [recorrido](../../../tests/browser_flow.py) ejecuta los [escenarios del navegador](../../../tests/browser_pages.py) mediante Flask y sin conexión. Comprueba fotos, selección con flechas, ayuda, pausa, música al volver a jugar, guardado del nombre y borrado de la clasificación conservando el récord.
- **Documentación** Spec Kit verifica la estructura de cada entrega. El comprobador del proyecto revisa los enlaces internos.

## Comparación visual de la entrega

Se compararon las huellas de capturas de la portada y del menú portátiles en Chromium a 390 × 844 y 1366 × 800 con movimiento reducido. También se compararon los píxeles de seis estados de Pygame en pantalla virtual. En ambos casos las imágenes coincidieron con las anteriores. Estas comparaciones puntuales complementan el recorrido automatizado. No se probaron pantallas táctiles ni altavoces físicos.
