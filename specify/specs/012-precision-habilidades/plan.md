# Plan de precisión

- Separar las órdenes de la trayectoria. [Web](../../../pantano/web/static/js/maneuvers.js) y [escritorio](../../../pantano/desktop/maneuvers.py) dividen el intervalo al terminar un impulso, una recarga o una ralentización. El tiempo sobrante se procesa como movimiento normal.
- Integrar el desplazamiento vertical por tramos de aceleración constante en [JavaScript](../../../pantano/web/static/js/trajectory.js) y [Python](../../../pantano/desktop/trajectory.py). Al cruzar la altura máxima se descuenta del planeo únicamente el tiempo de bajada.
- Leer los márgenes de [juego.json](../../../pantano/assets/juego.json). La cola guarda una petición reciente por acción. El estado del planeo distingue preparado, activo y agotado.
- Conservar la dirección de teclado en [los controles web](../../../pantano/web/static/js/controls.js) y [los eventos de Pygame](../../../pantano/desktop/input_events.py). En web, [la guía](../../../pantano/web/static/js/aim.js) calcula sobre una copia las posiciones y los contactos con islotes, sin alterar la partida.
- Verificar ambos motores, controles en Chromium y los archivos portátiles. La calibración se comprueba con [estas pruebas](quickstart.md).
