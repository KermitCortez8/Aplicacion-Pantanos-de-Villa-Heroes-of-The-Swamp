# Verificación de la entrega 013

Desde la raíz del proyecto, con el entorno virtual y Chromium instalados, ejecutar en PowerShell

```powershell
.\.venv\Scripts\python.exe app.py --exportar
.\.venv\Scripts\python.exe -m unittest discover -s tests
node --test tests/game.test.js
.\.venv\Scripts\python.exe -m tests.browser_flow
.\.venv\Scripts\python.exe specify/check.py
npm run check:size
```

1. Abrir [Jugar](../../../dist/Jugar.html#plataformas) o la edición de escritorio y elegir Plataformas.
2. Seguir a la derecha sin saltar. Tras cada caída comprobar un corazón menos y el sonido de agua. Al perder el tercero comprobar «Fin de partida», tiempo detenido, nivel, plumas y ausencia de guardado.
3. Pulsar R. Verificar tres corazones y música desde el inicio. Saltar hasta el primer manchón y tocarlo. Debe sonar un golpe y aparecer el aro sin pérdida de plumas.
4. Alcanzar una bandera con dos corazones y todas las plumas. Comprobar que suena la meta y se conservan las dos vidas.
5. Silenciar y repetir. Volver al menú con M desde el resultado y comprobar el récord anterior. En Vuelo comprobar que no aparecen los corazones.
