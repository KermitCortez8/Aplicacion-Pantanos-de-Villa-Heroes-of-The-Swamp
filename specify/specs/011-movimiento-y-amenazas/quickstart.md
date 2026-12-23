# Comprobación de movimiento y amenazas

Con el entorno de desarrollo activo, ejecutar desde la raíz en PowerShell.

```powershell
python app.py --exportar
python -m unittest discover -s tests
node --test tests/game.test.js
python -m tests.browser_flow
python specify/check.py
npm run check:size
```

1. Abrir [Inicio](../../../dist/Inicio.html) sin conexión. Elegir Plataformas, saltar, usar Dash y recoger una pluma. Repetir en silencio y comprobar también la pausa.
2. Caer al agua, volver al último apoyo estable y comprobar el aro de protección. En El totoral buscar las redes y la nube. Verificar que la red se rompe y la velocidad vuelve a la normalidad al salir de la nube.
3. En El mirador saltar al ver el aviso de los chorros y recoger las tres plumas con aro. Comprobar que desaparece La Mancha y que la bandera sigue exigiendo las demás plumas.
4. Repetir en escritorio con `python app.py --escritorio`. Confirmar que Vuelo admite el dash y conserva su récord.

[Pruebas del motor web](../../../tests/web/threats.js) · [Pruebas del motor de escritorio](../../../tests/test_threats.py)
