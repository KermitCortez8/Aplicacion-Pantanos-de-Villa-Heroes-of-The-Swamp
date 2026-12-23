# Plan de implementación · 001

[Especificación](spec.md) · [Investigación](research.md) · [Pruebas reproducibles](quickstart.md)

## Resumen y contexto técnico

Flask y Jinja entregan dos páginas. La portada en `/` consume fotografías locales y el arte del juego. La ruta `/game` conserva el menú y `/home` la guía. El exportador genera `Inicio.html` y `Jugar.html` mediante los mismos componentes. El enlace de regreso se muestra en el menú, nunca durante un vuelo. Python 3.12, módulos ES, Canvas 2D, CSS y Pygame CE conforman la base existente.

## Revisión de la constitución

| Principio | Decisión y comprobación |
| --- | --- |
| I. Humedal | Referencias de SERNANP y Ramsar. Tres fotografías de Wikimedia Commons con enlace individual y CC BY-SA 4.0. |
| II. Dos versiones | Probar Flask, archivos locales y Pygame. No cambiar el esquema de récords ni las reglas de vuelo. |
| III. Partidas | Separar el comienzo de un intento de la reanudación, con una sola instancia de audio por edición. |
| IV. Interfaz | Comprobar textos alternativos, controles nativos, teclado, foco, movimiento reducido y distintos anchos. |
| V. Componentes | Módulos de audio y controles aislados. Composición de plantillas y pruebas de estado sin dispositivo de sonido. |

## Estructura y contratos

- `pantano/web/pages.py` define las rutas y el mapa de recursos. `pantano/web/export.py` prepara las páginas portátiles. El modo local usa enlaces relativos. Las páginas web y portátiles tienen el mismo contenido.
- `pantano/web/templates/landing.html` compone la introducción, el refugio y las instrucciones. Las imágenes y créditos tienen una única fuente en `pantano/web/static/photos/creditos.json`. La galería se mejora con JavaScript cuando está disponible.
- `pantano/web/templates/index.html` compone las piezas de `pantano/web/templates/game/`. Los iconos y controles se reutilizan desde `pantano/web/templates/components/`.
- `pantano/web/static/js/main.js` coordina transiciones. La entrada se traduce en dirección o destino. El audio recibe órdenes de comenzar, pausar, continuar, silenciar y detener. El motor y los puntajes no acceden al reproductor.
- `pantano/desktop/` mantiene el menú nativo y aplica el mismo contrato musical con el mezclador de Pygame.

## Modelo de reproducción

| Evento | Tiempo de vuelo | Pista habilitada |
| --- | --- | --- |
| Portada o menú | Inactivo | Detenida |
| Jugar o reintentar | Cero | Se inicia en 0 y se repite |
| Termina la preparación | Comienza | Continúa sin nueva llamada de inicio |
| Pausa, pestaña oculta o pérdida de foco | Congelado | Pausada en el mismo punto |
| Continuar | Se reanuda tras la preparación | Continúa desde la posición guardada |
| Silenciar | Sin cambio | Sin audio audible |
| Fin o abandono | Terminado | Detenida y lista para un nuevo inicio |

El permiso de sonido y el estado del intento son independientes. El silencio web persiste en el navegador y el de escritorio durante la sesión. Sin backend de audio se conserva el juego. No se introducen servicios externos, compilador web ni cuentas.
