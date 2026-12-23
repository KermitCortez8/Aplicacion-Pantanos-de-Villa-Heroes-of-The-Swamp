# Verificación de la entrega 001

Desde la carpeta del proyecto, usa el entorno de desarrollo descrito en el [README](../../../README.md).

```powershell
.\.venv\Scripts\python.exe app.py --exportar
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
node --test tests/game.test.js
.\.venv\Scripts\python.exe -m tests.browser_flow
.\.venv\Scripts\python.exe specify\check.py
```

El recorrido de Chromium abre un servidor de prueba temporal en la interfaz local, lo cierra y verifica también la navegación entre los HTML con la red desactivada. No utiliza el perfil ni los puntajes personales.

## Comprobaciones de aceptación

| Criterio | Procedimiento | Resultado esperado |
| --- | --- | --- |
| CE01 | Cargar la portada, avanzar las fotos y abrir la guía. Pulsar Inicio y Jugar ahora. | Se muestran tres fotos con atribución. La portada no reproduce música. La guía se puede cerrar y el selector no inicia el vuelo automáticamente. |
| CE02 | Activar sonido, iniciar, pausar, continuar, dejar que el ave choque y reintentar. Repetir con el sonido silenciado. | La pista avanza durante la preparación, conserva su posición al pausar, se detiene al perder y vuelve a 0 al reintentar. El silencio se mantiene. |
| CE03 | Recorrer la portada a 320, 390, 768 y 1440 px. Usar Tab, Enter, Esc y toque. | No hay desplazamiento horizontal. Se puede usar la navegación, consultar las fotos y entrar al juego. La galería cambia a petición. |
| CE04 | Abrir `dist/Inicio.html` con `dist/Jugar.html` al lado, sin servidor. Probar también `/game`, `/home` y el menú de escritorio. | Los recursos de la partida son locales. La guía y los puntajes siguen disponibles. El escritorio conserva su récord propio. |

## Evidencia y límites

Se verificaron las rutas, el archivo portátil, las reglas y el ciclo musical. El test de navegador registra los tiempos del evento `playing` para distinguir un inicio desde cero de una continuación. El test de escritorio usa una ventana virtual y un doble del mezclador para las órdenes de audio. La comprobación no evalúa la salida acústica de altavoces físicos, dispositivos móviles reales ni conformidad completa con WCAG.
