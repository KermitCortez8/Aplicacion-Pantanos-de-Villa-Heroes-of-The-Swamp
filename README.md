# Héroes del Pantano

Abre **[dist/Inicio.html](dist/Inicio.html)** con doble clic para conocer los Pantanos de Villa y entrar al juego. Para ir directamente al selector de ave abre **[dist/Jugar.html](dist/Jugar.html)**. La portada y el juego funcionan sin conexión. Mantén ambos archivos juntos para navegar entre ellos. Solo los enlaces externos requieren internet.

El proyecto tiene dos ediciones. La web es la principal y se puede usar con Flask o con los dos archivos portátiles. La edición de computadora usa Pygame. En VS Code, pulsa **F5** y elige la edición que quieras ejecutar.

**[SPEC 000 · Base del proyecto](specify/specs/000-base-proyecto/spec.md)** reúne la portada, las aves, los modos de juego, las reglas, las tecnologías y la arquitectura. Para preparar una nueva entrega, consulta el [índice de Spec Kit](specify/README.md).

Elige **Vuelo** o **Plataformas**, selecciona la garza, el pato o el pelícano y pulsa **Jugar**.

## Plataformas

Cruza **La orilla**, **El totoral** y **El mirador** en el menor tiempo posible. La cámara sigue al ave durante todo el trayecto. Sigue la flecha hacia las plumas y llega a la bandera cuando las tengas todas. La marca blanca indica tu posición y los puntos dorados muestran las plumas pendientes.

| Recorrido | Islotes | Plumas | Manchones de aceite |
| --- | ---: | ---: | --- |
| La orilla | 22 | 8 | 3 patrullan y 1 salta |
| El totoral | 28 | 11 | 3 patrullan y 3 saltan |
| El mirador | 34 | 14 | 5 patrullan y 4 saltan |

**Nuevos peligros.** Las bolsas te siguen y las botellas ruedan junto al borde. Salta sobre las [redes](docs/redes.png) para evitar quedar atrapado durante 0,45 segundos. Las nubes verdes reducen la velocidad hasta 0,65 segundos después de dejarlas atrás.

**[La Mancha](docs/la-mancha.png)** aparece al final de El mirador. Cuando veas una línea amarilla punteada, salta para esquivar el chorro de petróleo. Cada pluma con aro turquesa le quita una carga. Tras la tercera desaparecen los chorros. Reúne también las plumas normales para cruzar la bandera.

**Salta sobre los [manchones de aceite](docs/aceite.png)** que llevan un signo de advertencia. Empiezas con **tres corazones para los tres recorridos**. Cada golpe de aceite, bolsa, botella o chorro de petróleo y cada caída al agua te quitan un corazón. Si te quedan vidas, vuelves al último islote estable con tus plumas y el reloj sigue avanzando. El aro te protege de golpes durante 1,25 segundos. Otra caída vuelve a costar una vida.

Al perder el último corazón verás la pantalla de [**Fin de partida**](docs/fin-de-partida.png), el tiempo y las plumas del nivel. **R** reinicia la ruta con tres corazones y **M** vuelve al menú. Solo las rutas completadas cuentan para el récord.

Los [islotes con franjas naranjas](docs/hundimiento.png) tiemblan al pisarlos. Tienes 1,1 segundos para saltar antes de que se hundan. Vuelven a aparecer 2,4 segundos después. El rombo lleno indica que hay una carga. Las tres aves comparten la clasificación de Plataformas.

| Ave | Habilidad | Cuándo usarla |
| --- | --- | --- |
| Pato | Dash | Salta y pulsa X para impulsarte hacia donde miras. En el aire también frena la caída. |
| Garza | Doble salto | Pulsa Espacio o Saltar por segunda vez en el aire. |
| Garza | Dash direccional | Mantén una dirección con las flechas o WASD y pulsa Mayús. En móvil, desliza el botón Dash hacia donde quieras ir. |
| Pelícano | Planeo | Pulsa C o Planeo en el salto. El planeo comienza al descender y dura hasta 0,9 s. Pulsa C otra vez o toca Bajar para cerrarlo. |

**[Guía de puntería](docs/punteria.png).** En la web, arrastra Dash con la garza o con cualquier ave en Vuelo. El círculo señala hasta dónde llegarías si ningún enemigo te intercepta. Vuelve al centro antes de soltar para cancelar. Un toque breve mantiene el dash habitual.

**Para encadenar movimientos**, puedes pulsar el dash hasta 90 ms antes de recuperar la carga. La garza también acepta el segundo salto durante los últimos 90 ms del impulso. Con el pato, pulsa la dirección antes de X para fijar el sentido.

Las cargas se recuperan al aterrizar. El dash de la garza se recarga en un mínimo de 0,55 s y el del pato en 0,42 s. El doble salto y el dash de la garza son independientes. La sombra marca el islote que tienes debajo.

[Ver el selector de Vuelo](docs/menu.png) · [Ver las habilidades](docs/habilidades.png) · [Ver el dash de la garza](docs/plataformas.png)

## Vuelo

Todas las aves tienen [dash direccional](docs/dash.png). Mantén una dirección y pulsa **Mayús**, o desliza **Dash** en la pantalla. La recarga dura 1,8 segundos. Evita atravesar los residuos durante el impulso, porque el choque sigue terminando la partida.

Las flechas rojas anuncian por dónde entrarán los residuos. El cronómetro muestra minutos, segundos y centésimas. La preparación y las pausas quedan fuera de la marca.

| Nivel | Tiempo de vuelo | Qué esquivar |
| --- | --- | --- |
| 1 | Desde el inicio | Llantas y bolsas |
| 2 | 15 s | Se suman botellas más rápidas |
| 3 | 35 s | Aparecen latas pequeñas y veloces |
| 4 | 60 s | Entran bidones grandes y lentos |

La [vista del nivel 3](docs/vuelo.png) muestra el cronómetro en plena partida. La barra del cronómetro avanza hasta el siguiente nivel. En el nivel 4 termina de llenarse a los 100 segundos, cuando se alcanza el ritmo máximo. Hay hasta siete avisos y obstáculos simultáneos.

![Portada de Héroes del Pantano](docs/portada.png)

La música empieza al pulsar **Jugar**. Se pausa al cambiar de pestaña y continúa donde se quedó al reanudar. Al terminar o abandonar se detiene. Cada nuevo intento empieza desde el primer segundo. El altavoz también controla los sonidos de salto, impulso, recogida de plumas, golpe, caída al agua, meta y derrota. En la web puedes reducir los efectos decorativos desde las preferencias de movimiento del sistema.

## Controles

| Acción | Control |
| --- | --- |
| Elegir modo | Clic o toque en el menú. En escritorio también puedes pulsar T. |
| Plataformas | ←/→ o A/D para avanzar. Espacio para saltar. Con la garza, ↑ y W apuntan hacia arriba. En móvil combina una flecha con Saltar. |
| Elegir ave | Clic, toque o flechas en el menú |
| Empezar | Jugar o P |
| Volar | Flechas, WASD o arrastrar sobre el paisaje |
| Pausar o continuar | Esc, P o el botón de pausa |
| Reintentar | R al terminar |
| Volver al menú | M durante la pausa o al terminar |
| Ver las instrucciones | Cómo jugar o I |

Cada modo tiene su propio récord. En Vuelo cuenta el mayor tiempo y en Plataformas el menor tiempo de un recorrido completo. En el navegador puedes guardar tu nombre si entras en los cinco mejores tiempos. Borrar la lista conserva el récord. Si el navegador bloquea el almacenamiento, los resultados solo duran esa sesión.

**Partidas de 2024.** La versión web lee las claves anteriores `record` y `scores` si usas el mismo navegador, perfil, dirección y puerto. El archivo local y el servidor web tienen almacenamientos independientes. Al cambiar de ruta un archivo local, algunos navegadores pueden mostrar otras marcas. La edición de escritorio conserva sus marcas en `data/record.txt` y `data/plataformas-marea.txt`. Los recorridos anteriores conservan `data/plataformas.txt`, `data/plataformas-largas.txt`, `data/plataformas-desafio.txt` y sus claves web originales. La clasificación con jefe final se guarda aparte.

## Desarrollo local

Para modificar el juego, usa los archivos fuente. Estos comandos para PowerShell parten de la carpeta del proyecto y se probaron con Python 3.12.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

| Tarea | Comando |
| --- | --- |
| Ejecutar Flask | `.\.venv\Scripts\python.exe app.py` |
| Ejecutar Pygame | `.\.venv\Scripts\python.exe app.py --escritorio` |
| Regenerar los HTML de `dist/` | `.\.venv\Scripts\python.exe app.py --exportar` |
| Probar Flask, la exportación y Pygame | `.\.venv\Scripts\python.exe -m unittest discover -s tests -v` |
| Revisar el límite de 100 líneas | `.\.venv\Scripts\python.exe -m unittest tests.test_code_size -v` o `npm run check:size` |
| Verificar las especificaciones y sus enlaces | `.\.venv\Scripts\python.exe specify\check.py` |
| Probar el motor web y los puntajes con Node.js | `node --test tests/game.test.js` |

Abre [el servidor local](http://127.0.0.1:5000/) al ejecutar Flask. La ruta `/` muestra la portada, `/game` abre el selector de ave, `/game#plataformas` preselecciona Plataformas y `/home` abre la guía. En la edición Pygame puedes pulsar V para alternar el sonido y Q para salir.

Las herramientas de desarrollo son opcionales para jugar. Para comprobar también la portada y el audio en Chromium, instala las dependencias de desarrollo, exporta los archivos y ejecuta el recorrido.

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m playwright install chromium
.\.venv\Scripts\python.exe app.py --exportar
.\.venv\Scripts\python.exe -m tests.browser_flow
```

## Regla de mantenimiento

Cada archivo de código propio, plantilla, estilo o prueba tiene un máximo de **100 líneas**, incluidos comentarios y líneas en blanco. Si crece, separa una función completa, como gestionar puntajes o convertir la entrada del ratón. Mantén las instrucciones legibles. La [prueba de tamaño](tests/test_code_size.py) informa de todos los archivos que superan el límite y corre con las pruebas de Python.

La [SPEC 003](specify/specs/003-modularizar-codigo/spec.md) explica el alcance. Los dos HTML generados en `dist/`, la copia histórica, dependencias y archivos administrados por Spec Kit quedan fuera del control.

## Ajustar el juego

En [pantano/assets/juego.json](pantano/assets/juego.json) se definen las reglas de las dos versiones. Reinicia el servidor o la aplicación de escritorio para cargar los cambios. Vuelve a exportar si quieres actualizar los archivos portátiles.

| Parámetro | Qué controla |
| --- | --- |
| `speed` | Velocidad del ave en unidades por segundo |
| `birdSize` y `birdRadius` | Tamaño del dibujo y radio de colisión del ave |
| `countdown` y `warning` | Segundos de preparación y de aviso antes de cada obstáculo |
| `hazardSpeed` y `hazardSize` | Velocidad base y tamaño de los residuos |
| `spawnInterval` y `minInterval` | Segundos entre apariciones al inicio y con la dificultad máxima |
| `rampSeconds` | Segundos hasta llegar a la dificultad máxima |
| `maxHazards` | Máximo de avisos y objetos simultáneos |
| `speedGain` y `speedVariation` | Aumento gradual de velocidad y variación aleatoria |
| `birds[].skill` y `platforms` | Habilidades, saltos, gravedad, niveles, islotes y manchones de aceite |
| `hazards` | Objetos ordenados por segundo de aparición, con escala, velocidad, giro y radio de colisión |

Para un inicio más fácil, sube `warning` de 0.75 a 1 y `spawnInterval` de 1.35 a 1.6. Usa valores positivos y mantén `minInterval` por debajo de `spawnInterval`.

## Dónde cambiar cada cosa

El proyecto se organiza por edición. [La arquitectura de la SPEC 000](specify/specs/000-base-proyecto/spec.md#arquitectura) muestra cómo se relacionan las piezas. La [investigación de la 002](specify/specs/002-organizar-proyecto/research.md) explica las decisiones.

| Ubicación | Responsabilidad |
| --- | --- |
| [app.py](app.py) | Arranque de la web, escritorio y exportación. |
| [dist/](dist/) | Páginas portátiles generadas. Copia la carpeta completa para jugar sin conexión. |
| [pantano/assets/](pantano/assets/) | Reglas, ilustraciones, pista y [licencia de la fuente](pantano/assets/fonts/OFL.txt) compartidas por ambas ediciones. |
| [pantano/web/](pantano/web/) | Aplicación Flask, rutas, exportación y [plantillas](pantano/web/templates/). |
| [pantano/web/static/](pantano/web/static/) | Estilos, módulos JavaScript y fotografías con [créditos y fuentes](pantano/web/static/photos/creditos.json) bajo [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). |
| [pantano/desktop/](pantano/desktop/) | Control de la partida, simulación, dibujo, sonido y guardado nativo. |
| `data/` | Récords locales por modo. El juego crea la carpeta al guardar la primera mejora. |
| [tests/](tests/) | Pruebas de ambas ediciones, del servidor y de la navegación sin conexión. |
| [specify/](specify/README.md) | GitHub Spec Kit, constitución, especificaciones, planes, tareas e investigación. |
| [docs/](docs/) | Capturas y [procedencia del arte](docs/arte.txt). |
| `archivo/original-2024/` | Copia local de la versión histórica, excluida de la ejecución. |

Para cambiar la portada, edita [landing.html](pantano/web/templates/landing.html), sus [estilos base](pantano/web/static/css/landing.css), los [estilos de cada sección](pantano/web/static/css/landing/) o su [comportamiento](pantano/web/static/js/landing.js). Después ejecuta `app.py --exportar` con el Python del entorno y sigue la [guía de verificación](specify/specs/010-identidad-y-experiencia/quickstart.md).
