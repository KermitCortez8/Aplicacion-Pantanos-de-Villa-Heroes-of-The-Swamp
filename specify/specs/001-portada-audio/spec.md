# 001 · Entrada al humedal y música de cada vuelo

**Fecha** 2026-12-15 · **Ámbito** Navegador y continuidad del audio en escritorio

## Historias y aceptación

### HU1 · Conocer el juego y el refugio (P1)
Como visitante, quiero saber qué voy a jugar y ver el lugar real antes de iniciar un vuelo.

- Desde la portada identifico la actividad, las tres aves disponibles, los obstáculos, el objetivo y cómo moverme.
- Puedo consultar tres fotografías reales del lugar, ver su autor y licencia, y abrir referencias oficiales. Decido cuándo cambiar de foto.
- Al pulsar «Jugar ahora» llego al selector de ave sin iniciar la partida. Puedo regresar a la portada desde el menú. Los accesos previos al juego y la guía siguen disponibles.

### HU2 · Escuchar una partida coherente (P1)
Como jugador, quiero que cada intento empiece con el inicio de la pista y que una pausa conserve dónde me quedé.

- Dado un vuelo con audio, al pausar o perder el foco se detienen tiempo y música. Al volver a la pestaña la partida sigue pausada hasta que elija continuar.
- Al chocar o abandonar se detiene la música. Tanto «Reintentar» como empezar desde el menú reproducen la pista desde cero.
- Si silencio el juego, reintentar no activa el sonido. Si la reproducción falla, puedo seguir jugando.

### HU3 · Jugar con el dispositivo disponible (P2)
Como visitante, quiero usar la portada con teclado, ratón o toque y elegir entre navegador y computadora.

- La portada se puede leer en 320 px de ancho y en escritorio. El foco se distingue y las acciones tienen nombres. La galería no cambia por sí sola.
- Puedo abrir la portada y llegar al selector desde los archivos locales sin conexión. Los enlaces a información oficial necesitan internet. La edición de escritorio conserva su menú y récord.

## Requisitos funcionales

| ID | Compromiso | Historia |
| --- | --- | --- |
| RF01 | Explicar el reto y ofrecer una entrada directa a jugar, ayuda y guía de aves. | HU1 |
| RF02 | Diferenciar arte de juego y fotos documentales. Mostrar referencias, autores y licencias. | HU1 |
| RF03 | Reiniciar la pista en cada intento y detenerla al terminar o abandonar. | HU2 |
| RF04 | Conservar la posición al pausar. Respetar el silencio y tolerar fallos de reproducción. | HU2 |
| RF05 | Mantener navegación adaptable y controles operables sin depender del ratón. | HU3 |
| RF06 | Mantener la edición portátil y la partida en computadora, con récords independientes. | HU3 |

## Casos límite y supuestos

Una foto faltante conserva un texto alternativo. Sin JavaScript, el contenido y los enlaces de la portada siguen siendo legibles. Una acción de audio tardía de un intento anterior no debe modificar el nuevo. Una pausa en la cuenta regresiva mantiene el tiempo de vuelo en cero. Cambiar de edición no sincroniza datos.

Se conserva la pista existente. El momento elegido para iniciar la música es la preparación tras pulsar Jugar. Quedan fuera las cuentas, clasificaciones en línea, publicación y nuevos niveles.

## Resultados medibles

- CE01 · Una acción desde la portada abre el selector. Tres fotos tienen texto alternativo, crédito y licencia. Hay dos referencias institucionales.
- CE02 · Un intento nuevo invoca la reproducción desde el segundo cero. Al pausar no avanza la posición, al continuar se conserva y al perder se detiene. Verificar en web y escritorio.
- CE03 · Ningún desbordamiento horizontal en las vistas de prueba de 320, 390, 768 y 1440 px. Se puede llegar al juego por teclado y toque.
- CE04 · Se mantienen los accesos anteriores, el guardado local y los archivos portátiles. El silencio y un rechazo de reproducción no impiden iniciar el vuelo.
