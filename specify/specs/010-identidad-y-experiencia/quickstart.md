# Verificación de la interfaz

Desde la raíz, con el entorno de desarrollo del [README](../../../README.md) activo, ejecutar en PowerShell.

```powershell
python app.py --exportar
python -m unittest discover -s tests
node --test tests/game.test.js
python -m tests.browser_flow
python specify/check.py
npm run check:size
```

1. Abrir [Inicio](../../../dist/Inicio.html) sin conexión. Consultar las fotos y seguir el enlace Jugar en Plataformas. Debe abrirse ese modo con el sonido detenido.
2. Cambiar de ave por teclado. Verificar el consejo, el retrato y las teclas. Repetir a 320 × 568 y 568 × 320. En táctil comprobar que se indican los nombres de los botones.
3. Comprobar que al pausar queda visible el tiempo y que reanudar conserva la partida. Al reintentar el audio vuelve al inicio.
4. Ejecutar `python app.py --escritorio`. Usar T para cambiar de modo, C para cambiar de ave y P para empezar. Repetir con ratón después de redimensionar la ventana.

Las pruebas de navegador se ejecutan en Chromium con Flask y sobre archivos locales. Las pruebas de escritorio utilizan una superficie de Pygame con salida simulada.
