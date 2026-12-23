# Verificación de habilidades

Con el entorno activo, ejecutar desde la raíz.

```powershell
python app.py --exportar
python -m unittest discover -s tests
node --test tests/game.test.js
python -m tests.browser_flow
python specify/check.py
npm run check:size
```

- En [Jugar](../../../dist/Jugar.html), elegir Plataformas y la garza. Deslizar Dash en diagonal, comprobar el [indicador](../../../docs/punteria.png) y regresar al punto de partida antes de soltar. Se conserva la carga.
- En Vuelo, apuntar en un ángulo intermedio y soltar. El impulso sigue la dirección de la guía.
- Con el pato, pulsar una dirección y X y cambiar de dirección enseguida. El impulso conserva la dirección original.
- Con el pelícano, pulsar C durante la subida y esperar al descenso. Volver a pulsar C o tocar Bajar para aterrizar antes.
- En Pygame, repetir las maniobras de teclado tras ejecutar `python app.py --escritorio`.

Las pruebas de [JavaScript](../../../tests/web/precision.js) y [Python](../../../tests/test_precision.py) comparan posiciones a tiempos iguales en espacio libre. No requieren una pantalla física con seis frecuencias distintas.
