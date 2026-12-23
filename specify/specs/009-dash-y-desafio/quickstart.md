# Verificar el dash y el desafío

1. Abre [Jugar](../../../dist/Jugar.html) o usa `python app.py --escritorio` desde la raíz.
2. En Plataformas elige la garza. Pulsa Espacio dos veces, mantén arriba y derecha y pulsa Mayús. La estela debe ser diagonal. Comprueba que el impulso se vuelve a habilitar al aterrizar tras la recarga.
3. En móvil desliza el botón Dash, observa hacia dónde apunta la flecha y suelta. El botón Saltar admite una segunda pulsación en el aire.
4. Elige el pato y comprueba que X impulsa en horizontal. Cambia al pelícano y usa C durante la caída para planear.
5. Espera en el primer [islote con franjas](../../../docs/hundimiento.png). Pausa durante el temblor y vuelve a jugar. El islote se hunde y el ave vuelve al último apoyo estable sin perder plumas.
6. En [Vuelo](../../../docs/dash.png), prueba el dash con las tres aves. Comprueba la recarga de 1,8 s y que un choque durante el impulso termina la partida.

## Comandos desde la raíz del juego

```powershell
python -m unittest discover -s tests
node --test tests/game.test.js
python app.py --exportar
python -m tests.browser_flow
python specify/check.py
```

El escenario de Chromium comprueba los controles con gestos táctiles emulados en Flask y en la distribución local sin red.
