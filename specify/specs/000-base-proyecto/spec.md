# SPEC 000 · Héroes del Pantano

**Especificación base del proyecto** · Versión 1.11.0 · 23 de diciembre de 2026  
**Estado** Referencia del producto existente, actualizada hasta la [entrega 013](../013-vidas-y-sonido/spec.md).  
**Prioridad** Navegador. La edición de computadora ofrece los mismos dos modos.

Héroes del Pantano es un videojuego arcade 2D, en español y para una persona. El jugador elige una de tres aves. En **Vuelo** se desplaza libremente sobre un humedal y esquiva bolsas, llantas, botellas, latas y bidones durante el mayor tiempo posible. El primer choque termina el intento. El tiempo de vuelo es el puntaje. En **Plataformas** evita residuos y chorros de petróleo, recoge 33 plumas y cruza tres recorridos en el menor tiempo posible con tres corazones para toda la partida.

La portada conecta esa experiencia con el Refugio de Vida Silvestre Los Pantanos de Villa, en Chorrillos, Lima. Las fotografías y la guía invitan a conocer sus aves y a cuidar el humedal. El paisaje ilustrado y las trayectorias de los residuos son recursos del juego.

**Decisión técnica de base.** La edición web usa Python, Flask y Jinja para entregar las páginas, y JavaScript con Canvas 2D para jugar en el navegador. La edición de computadora usa Python y Pygame CE. Ambas leen la misma configuración y reutilizan recursos gráficos y sonoros. Cada una ejecuta su propia simulación y guarda sus resultados localmente.

| Si quieres saber… | Consulta |
| --- | --- |
| Qué ofrece cada edición y qué puede hacer el jugador | [Recorridos](#recorridos) |
| Qué incluye la portada y qué distingue a las aves | [Portada](#portada) · [Personajes](#personajes) |
| Cómo se juega, se pierde y se reintenta | [Estados](#estados) · [Controles](#controles) · [Mecánicas](#mecanicas) |
| Qué se conserva al pausar, perder o cerrar | [Audio](#audio) · [Puntajes y datos](#datos) |
| Cómo se organiza el código y dónde cambiarlo | [Tecnologías](#tecnologias) · [Arquitectura](#arquitectura) · [Parámetros](#parametros) |
| Cómo comprobar una modificación | [Aceptación](#aceptacion) · [Mantenimiento](#mantenimiento) · [Plan de verificación](plan.md) |

<a id="recorridos"></a>

## 1. Escenarios de usuario y pruebas

### HU01 · Entender la misión antes de jugar · P1

Un visitante debe poder descubrir el humedal y entender el reto sin iniciar el cronómetro. Desde la portada, **Jugar ahora** abre el menú con las tres aves. **Cómo jugar** lleva a las instrucciones. **Guía de aves** abre las fichas. Cerrar la guía deja al visitante en el selector.

**Prueba independiente.** Abrir la portada, recorrer las tres fotografías, leer los controles y entrar al selector. El reloj sigue en cero y la música está detenida.

### HU02 · Completar un vuelo y volver a intentarlo · P1

Quien ya conoce el juego puede entrar directamente al menú, elegir un ave, pulsar **Jugar**, esperar la cuenta regresiva y evitar los residuos. Al chocar ve su tiempo y puede volver a jugar con la misma ave.

**Prueba independiente.** Elegir el pelícano, empezar y dejar que un residuo alcance al personaje. Al reintentar, el pelícano vuelve al centro, desaparecen los obstáculos anteriores y el tiempo vuelve a cero.

### HU03 · Interrumpir la partida sin perder progreso · P1

El jugador puede detener el vuelo y la música juntos. Si cambia de ventana o pestaña, el juego espera una acción explícita para continuar. También puede abandonar el intento desde la pausa.

**Prueba independiente.** Pausar en pleno vuelo, esperar cinco segundos y continuar. El tiempo y las posiciones se conservan durante la espera. Abandonar desde la pausa vuelve al menú sin registrar una marca.

### HU04 · Comparar resultados personales · P2

Al finalizar, el jugador ve si superó su récord. En la web también puede añadir un nombre a un tiempo que clasifique. En escritorio puede consultar su mejor tiempo al abrir otra vez el juego.

**Prueba independiente.** Terminar un intento que supere el récord, omitir el nombre y volver al menú. El récord cambia aunque no se haya añadido una fila a la clasificación.

### HU05 · Elegir cómo jugar · P2

| Experiencia | Entrada | Funciones particulares |
| --- | --- | --- |
| Web con servidor | Portada `/`, menú `/game`, guía `/home` | Navegación completa, juego adaptable, ratón, toque y teclado. |
| Web portátil | [dist/Inicio.html](../../../dist/Inicio.html), [dist/Jugar.html](../../../dist/Jugar.html), `dist/Jugar.html#guia` | Mismas páginas con recursos incrustados. Guardar los dos HTML juntos para navegar entre ellos. |
| Computadora | [app.py --escritorio](../../../app.py) | Ventana redimensionable, selector, instrucciones, ambos modos, récords, sonido y salida. Arranca en el menú. |

**Prueba independiente.** Con la red desactivada, pasar de Inicio a Jugar y completar un intento. Ejecutar la edición de computadora sin servidor y comprobar que puede empezar con el ave predeterminada.

### HU06 · Completar los recorridos de plataformas · P1

El jugador elige Plataformas y salta de un islote al siguiente con cualquiera de las tres aves. Reúne todas las plumas y llega a la bandera en cada nivel.

**Prueba independiente.** Terminar los tres niveles en una partida, repetir con un tiempo menor y volver a Vuelo. La mejora queda en Plataformas y el récord de Vuelo se conserva.

### Casos límite

- Si la web no puede leer una marca, descarta el dato inválido. Si no puede escribir, la sesión puede continuar en memoria. En escritorio un archivo ausente o inválido da un récord inicial de cero.
- Si el sonido falla o el navegador rechaza la reproducción, el vuelo sigue disponible. La web avisa del fallo. El escritorio puede funcionar sin mezclador.
- Si no se pueden decodificar las aves o alguno de los cinco obstáculos, el botón web de inicio queda deshabilitado y se informa del error. La portada conserva texto y enlaces sin JavaScript. La partida web necesita JavaScript.
- Si cambia la orientación durante el vuelo, la web adapta las posiciones al nuevo espacio y limpia la entrada anterior. Si se pierde el foco, prevalece la pausa.
- Si no hay conexión, la portada portátil conserva las fotos y sus créditos. Los enlaces a las fuentes externas requieren red.

## 2. Requisitos funcionales

<a id="portada"></a>

### RF01 · Portada web o landing page

La [vista de referencia](../../../docs/portada.png) distingue la aventura ilustrada de las fotografías documentales. La portada permanece en silencio.

| Sección | Contenido y acción esperada |
| --- | --- |
| Cabecera | Emblema de Pantanos de Villa con enlace al inicio, Cómo jugar, El refugio y Guía de aves. En pantallas estrechas la navegación se contrae en un menú. |
| Presentación | Título sobre el atardecer del humedal, tres aves en vuelo, botón Jugar ahora y enlace Descubre el juego. |
| El refugio | Ubicación, lagunas, totorales y aves residentes y migratorias. La portada atribuye las 263,27 hectáreas del refugio al [SERNANP](https://www.gob.pe/institucion/sernanp/informes-publicaciones/1833908-refugio-de-vida-silvestre-lospantanos-de-villa) y enlaza el [sitio Ramsar 884](https://rsis.ramsar.org/ris/884). |
| Galería | Fotografías reales de la bandada, las garzas y la laguna Génesis. Anterior y Siguiente permiten recorrerlas en ciclo. Se muestran posición, autor, original y licencia. Sin avance automático. |
| Cómo jugar | Dos escenas ilustran los objetivos y controles. Cada enlace abre el selector en el modo correspondiente. Plataformas usa el fragmento `#plataformas`. |
| Pie | Nombre del proyecto y vuelta al inicio de la página. |

Al volver a la portada desde el menú web se conserva la preferencia de ave si el almacenamiento está disponible. La portada no modifica tiempos ni resultados.

<a id="personajes"></a>

### RF02 · Menú, personajes y guía

El [menú de referencia](../../../docs/menu.png) muestra los dos modos, el récord correspondiente, tres opciones de ave, el botón Jugar y la ayuda. La web añade puntajes, guía, regreso a Inicio y pantalla completa cuando está disponible. El [selector de escritorio](../../../pantano/desktop/menu.py) ofrece Salir. La primera elección es la garza. Al elegir otra ave se actualizan el retrato y la indicación de movimiento. El selector adapta los consejos a teclas o gestos y oculta el retrato ampliado cuando falta espacio.

| Orden | Personaje | Cómo se reconoce | Contenido de su ficha web |
| --- | --- | --- | --- |
| 0 | Garza blanca | Plumaje blanco, cuello curvo y pico fino | Pliega el cuello al volar y lo extiende al pescar. |
| 1 | Pato | Cabeza verde, pico amarillo y alas pardas | Usa las patas palmeadas para nadar y se acicala para proteger el plumaje. |
| 2 | Pelícano peruano | Alas oscuras y pico grande con bolsa anaranjada | Recoge peces en la bolsa del pico y deja salir el agua. |

En Vuelo las tres aves tienen la misma velocidad, tamaño de juego y radio de colisión. En Plataformas comparten el movimiento básico y cada una recibe una habilidad propia, visible en el [selector](../../../docs/habilidades.png). La selección se mantiene al reintentar. La guía web incluye «Sobre el juego» y consejos para observar aves a distancia y llevarse los residuos. La versión de escritorio presenta los personajes en el selector.

<a id="estados"></a>

### RF03 · Modo de juego y estados

**Vuelo** es el modo inicial de supervivencia continua, excepto si se accede directamente a Plataformas. **Plataformas** consiste en completar tres niveles contra el reloj. Ambos admiten reintentos ilimitados. Al regresar al menú se conserva el modo hasta cambiarlo o cerrar el juego.

| Estado | Qué observa el jugador | Cómo sale |
| --- | --- | --- |
| Menú | Modo, ave seleccionada, récord, acciones y ayuda. El reloj no avanza. | Jugar crea un intento. Cerrar una consulta devuelve al menú. |
| Preparación | Cuenta regresiva inicial de 3 segundos. Se inicia la pista si está habilitada. | Al llegar a cero comienza la partida. Se puede pausar antes. |
| Vuelo | Ave, avisos, residuos, cronómetro, nivel, barra de avance y pausa. En pantallas de hasta 680 px de ancho el récord se consulta en el menú. | Un choque termina el vuelo. Una pausa manual o pérdida de foco lo congela. |
| Plataformas | Ave, corazones, islotes, contador de plumas, bandera, nivel y cronómetro. | La bandera con todas las plumas avanza al siguiente nivel o termina el tercer recorrido. Perder el último corazón termina la partida. |
| Pausa | El tiempo, la simulación y la pista quedan detenidos. | Continuar conserva el intento y vuelve a la preparación. Menú lo descarta. |
| Resultado | Tiempo final y resultado. En la web se puede guardar un nombre si clasifica. | Reintentar crea un intento limpio. Menú permite cambiar de ave. |

Al continuar se concede al menos un segundo de preparación. Si la pausa ocurrió durante la cuenta inicial, se conserva el tiempo de preparación restante cuando supera ese segundo. La espera nunca puntúa.

<a id="controles"></a>

### RF04 · Controles

| Acción | Navegador | Computadora |
| --- | --- | --- |
| Elegir modo | Botones Vuelo y Plataformas | Botones o tecla T |
| Plataformas | ←/→ o A/D y Espacio para saltar. W o ↑ también saltan con el pato y el pelícano. Botones táctiles simultáneos. | Mismas teclas. |
| Elegir ave | Clic, toque o flechas. C enfoca la selección. | Clic o flechas. C pasa al ave siguiente. |
| Empezar | Jugar, P o Enter desde la selección | Jugar, P, Enter o espacio |
| Habilidad de Plataformas | Garza con segundo salto, pato con X y pelícano con C. En móvil, Saltar de nuevo, Dash o Planeo. | Mismas teclas. |
| Dash direccional | Flechas o WASD con Mayús, o deslizar el botón Dash. | Mayús con flechas o WASD. |
| Volar | Flechas, WASD o arrastre con ratón o dedo | Flechas, WASD o arrastre con ratón |
| Consultar ayuda | Cómo jugar o I. Esc cierra. | Cómo jugar o I. B, Esc o Enter vuelven. |
| Pausar y continuar | Botones, Esc o P | Botones, Esc o P. Enter también continúa. |
| Reintentar tras el resultado | Reintentar o R | Reintentar, R, Enter o espacio |
| Volver al menú | M desde pausa o resultado. Esc o Q desde el resultado. | M desde pausa o resultado. Esc desde el resultado. |
| Puntajes | L desde el menú. N enfoca el nombre si se puede guardar. | Récord automático sin formulario. |
| Sonido y ventana | Altavoz y control de pantalla completa si se admite. | Botón de sonido o V. Q cierra la aplicación. |

La escritura del nombre en la web tiene prioridad sobre los atajos de partida. En móvil se puede completar el recorrido con controles visibles.

<a id="mecanicas"></a>

### RF05 · Movimiento, obstáculos y dificultad de Vuelo

La [captura del nivel 3](../../../docs/vuelo.png) muestra el cronómetro, la barra y los cuatro residuos disponibles a los 40 segundos.

1. **Movimiento libre.** El ave aparece centrada, mirando a la derecha. Se desplaza en ambos ejes y se orienta al moverse hacia un lado. La diagonal mantiene la velocidad máxima del movimiento recto. Al arrastrar, el ave se dirige al destino sin teletransportarse. El centro permanece dentro del margen de juego.
2. **Aviso.** Antes de cada residuo aparece una flecha roja en uno de los cuatro bordes. El aviso dura 0,75 segundos y es inofensivo. La primera advertencia se genera al comenzar la simulación.
3. **Trayectoria.** Cada residuo cruza en línea recta hacia la posición del ave al generarse o hacia un punto cercano. El residuo no persigue al jugador después. Al salir del área se retira.
4. **Dificultad.** Durante 100 segundos los intervalos disminuyen y la velocidad base aumenta gradualmente. El nivel 1 incluye llantas y bolsas. Los niveles 2, 3 y 4 incorporan una botella a los 15 s, una lata a los 35 s y un bidón a los 60 s. El objeto nuevo ocupa el primer turno disponible. Hay hasta siete residuos y avisos simultáneos. Los objetos en vuelo conservan su rapidez. La barra indica el avance hasta el siguiente nivel y en el cuarto se llena al alcanzar el ritmo máximo.
5. **Choque.** Se comparan círculos alrededor del ave y del residuo. El primer solapamiento termina el intento. Los márgenes transparentes de las imágenes y el extremo de un ala no definen por sí solos una colisión.

### RF06 · Pausa, reintento y tiempo válido

El reloj solo acumula tiempo de juego activo. Reintentar en Plataformas restablece los tres corazones, los tres recorridos y las 33 plumas. Al pausar se dejan de crear y mover obstáculos. Volver a la ventana no reanuda el intento por sí solo. Reintentar restablece el tiempo, la posición, la orientación, los residuos, los avisos y la dificultad. Mantiene el personaje, el récord y el ajuste de sonido.

<a id="audio"></a>

### RF07 · Música

| Evento | Comportamiento |
| --- | --- |
| Portada, menú, guía o ayuda | Silencio. Activar el altavoz en el menú habilita el siguiente intento. |
| Jugar o reintentar | La pista empieza desde el segundo cero al iniciar la preparación, si está habilitada. Se repite durante el intento. |
| Pasar de preparación a vuelo | La pista continúa sin duplicarse. |
| Pausar o perder el foco | Se conserva la posición musical. |
| Continuar | La pista se reanuda desde la posición guardada si el sonido está activo. |
| Silenciar durante el intento | Se interrumpe el sonido sin detener el vuelo. Reactivarlo continúa la pista del mismo intento. |
| Terminar el intento o abandonar | Se detiene la pista. La siguiente partida empieza desde cero, incluso si se perdió con el sonido apagado y se volvió a activar. |

<a id="datos"></a>

### RF08 · Puntuación, récord y clasificación

- El resultado se registra hasta la última **centésima completa** de juego. Cronómetro, pausa, resultado, récord y clasificación usan `MM:SS.cc`. Un vuelo de 64,909 segundos se muestra y guarda como `01:04.90`. Las marcas enteras anteriores se conservan con dos ceros decimales.
- En Vuelo, al chocar, un tiempo estrictamente mayor actualiza el récord automáticamente. Empatarlo no genera un nuevo récord. Abandonar desde pausa no registra resultado.
- En la web se permiten hasta cinco tiempos con nombre por modo, ordenados de mayor a menor en Vuelo y de menor a mayor en Plataformas. Si hay menos de cinco filas se admite cualquier tiempo válido. Con la tabla llena hay que superar al quinto. Un empate con el último queda fuera.
- Guardar es opcional y se permite una vez por intento. Se admiten hasta 12 caracteres y se rechaza un nombre vacío o formado únicamente por espacios. Borrar la lista requiere confirmación y conserva el récord.
- El escritorio conserva un récord por modo sin nombres. La web recuerda además el ave y el sonido cuando puede guardar preferencias. Los resultados no se sincronizan entre dispositivos, archivos portátiles y servidores.

### RF09 · Presentación y accesibilidad

La interfaz usa español, tipografía retro Jersey 10 en títulos y controles, paneles azul noche, acentos dorados y verde agua, paisajes de atardecer y dos fotogramas de aleteo por ave. En la web se usa la tipografía del sistema para los párrafos. La pausa recuerda el movimiento elegido. El fondo web cambia con la orientación. Las fotografías del refugio se identifican en una galería separada del arte del juego.

La navegación web debe conservar el foco visible, etiquetas comprensibles, controles de teclado y texto alternativo para las fotografías. Los peligros se anuncian visualmente por forma y posición, además del color. La preferencia de movimiento reducido limita los adornos animados. La referencia de diseño es WCAG 2.2 AA. La comprobación actual no equivale a una auditoría completa.

### RF10 · Plataformas

La [vista de la partida](../../../docs/plataformas.png) muestra el primer recorrido. Los tres niveles suman 84 islotes y 33 plumas. El jugador puede retroceder. Si sobrevive a una caída, vuelve al último apoyo estable y conserva las plumas. El tiempo sigue corriendo. La bandera exige todas las plumas del nivel. La barra indica la fracción recogida. Se guarda el menor tiempo positivo al terminar los tres recorridos.

| Nivel | Recorrido | Cambio |
| --- | --- | --- |
| 1 | La orilla | 22 islotes, 3 frágiles, 8 plumas, 3 patrullas y 1 saltador. |
| 2 | El totoral | 28 islotes, 5 frágiles, 11 plumas, 3 patrullas y 3 saltadores. |
| 3 | El mirador | 34 islotes, 7 frágiles, 14 plumas, 5 patrullas y 4 saltadores. |

Los mapas se expresan como listas de posición horizontal, altura superior, ancho y amplitud vertical opcional. Las anchuras son 4311, 5466 y 6718 unidades, con 600 de altura. La cámara horizontal sigue al ave en ambas ediciones y se detiene en los extremos. La velocidad horizontal es de 310 unidades por segundo, el impulso vertical de 680 y la gravedad de 1700 unidades por segundo al cuadrado. El ave atraviesa un apoyo al subir y aterriza al cruzarlo de bajada. Se admite un salto hasta 100 ms después de salir del borde y se recuerda una pulsación hasta 130 ms antes de aterrizar.

### RF11 · Habilidades de Plataformas

Las habilidades se activan una vez por pulsación. El rombo lleno señala la disponibilidad. Al posarse se recupera la carga, respetando el tiempo mínimo entre impulsos del pato. Una caída, un nuevo nivel y un reintento restablecen la carga. La pausa congela el movimiento y los temporizadores. La clasificación de Plataformas sigue siendo común a las tres aves y separa las marcas de la 011 de las anteriores.

| Ave | Acción | Parámetros |
| --- | --- | --- |
| Pato | Dash en el suelo o el aire. Mantiene la dirección elegida, conserva el ascenso y frena la caída. Permite saltar al salir del borde. | 920 unidades/s durante 0,15 s. Recarga mínima de 0,42 s. |
| Garza | Doble salto en el aire y dash independiente en cualquier dirección. | Impulso adicional de 520 unidades/s. Límite superior de los pies en y = 78. |
| Pelícano | Planeo en el aire. | Hasta 0,9 s a un máximo de 85 unidades/s. Se puede preparar durante el ascenso. Empieza al bajar y se cierra antes con C o Bajar. |

Mientras la rapidez vertical es inferior a 85 unidades/s en la parte alta del salto, se aplica el 68 % de la gravedad. Una sombra anticipa el apoyo bajo el ave. Las estelas y partículas decorativas se omiten en la web con movimiento reducido.

### RF12 · Enemigos y orientación

Los [manchones de aceite](../../../docs/aceite.png) son criaturas ficticias que representan la contaminación. Patrullan el hueco entre dos islotes o saltan desde abajo. Cada enemigo lleva una advertencia. Un contacto a menos de 39 unidades del centro de colisión del ave resta un corazón. Si conserva alguna vida, el ave vuelve al último apoyo seguro, conserva las plumas y recupera la habilidad. Un aro indica protección ante los manchones durante 1,25 segundos de juego activo tras un impacto o caída. La pausa congela el recorrido y la protección.

El indicador de recorrido muestra la posición del ave y las plumas. La flecha apunta a la primera pluma pendiente o a la bandera cuando el nivel está completo. Si quedó una pluma atrás se señala el camino de vuelta. Los consejos se adaptan al inicio del tramo, al peligro cercano y a la causa de reaparición.

Las bolsas persiguen al ave en torno a un hueco. Las botellas ruedan junto al borde del islote. En ambos casos el contacto devuelve al ave al último apoyo seguro. Las [redes](../../../docs/redes.png) se rompen tras inmovilizar al ave 0,45 s. Las nubes verdes reducen la marcha al 62 % durante el contacto y hasta 0,65 s después.

[La Mancha](../../../docs/la-mancha.png) aparece al final de El mirador. Una línea amarilla punteada anticipa un chorro peligroso. Las plumas de los islotes de índice 27, 29 y 32 tienen aro turquesa y eliminan una carga cada una. La siguiente fase reinicia el aviso. Sin cargas cesan los chorros. La bandera sigue exigiendo todas las plumas.

En ambas ediciones el paisaje se mueve por capas y los eventos visuales siguen el reloj del intento. Se muestran salpicaduras al caer, plumas durante el dash, destellos al recoger y una celebración al cambiar de recorrido. El altavoz controla la música y los efectos de salto, impulso, premio, golpe, caída al agua, meta y derrota.

### RF13 · Impulso direccional y apoyos frágiles

En la web, la [guía de puntería](../../../docs/punteria.png) muestra el alcance del dash al arrastrar al menos 9 píxeles. Volver al centro antes de soltar cancela el gesto. Se corrigen desviaciones de hasta 6° hacia los ejes y diagonales. Los demás ángulos se mantienen libres. La guía tiene en cuenta los apoyos y los bordes. No anticipa los impactos con enemigos.

Una pulsación de impulso se conserva hasta 90 ms mientras se recupera la carga. El salto de la garza también se puede preparar durante los últimos 90 ms del dash. La trayectoria vertical se calcula por tramos y cada impulso termina en su tiempo exacto dentro del fotograma.

La garza en Plataformas y todas las aves en [Vuelo](../../../docs/dash.png) se impulsan con Mayús y una dirección o con un gesto sobre Dash. Sin dirección, el ave se impulsa hacia donde mira. La dirección se registra al pulsar la tecla con una dirección marcada o al soltar el gesto. En espacio libre recorre 168 unidades a 1050 unidades/s durante 0,16 s. Los límites de la escena y las colisiones siguen activos. En Vuelo se recarga en 1,8 s. En Plataformas se requiere un apoyo después del impulso y al menos 0,55 s desde su inicio. El salto adicional de la garza tiene su propia carga.

Los [apoyos frágiles](../../../docs/hundimiento.png) muestran franjas naranjas. El contacto inicia un temblor y una barra de 1,1 s. Al terminar se hunden durante 2,4 s. Los puntos de reaparición se guardan únicamente en apoyos estables. Pausar congela estos tiempos y los del impulso.

### RF14 · Vidas y fin de partida en Plataformas

El intento comienza con tres corazones definidos en `platforms.lives`. Las banderas conservan las vidas restantes. Aceite, bolsas, botellas, chorros y caídas al agua cuestan un corazón por incidente. El aro protege de nuevos impactos durante 1,25 segundos. Una caída posterior cuenta aun con el aro activo. Las redes atrapan y las nubes ralentizan sin daño directo.

Al perder la última vida se detienen la simulación y la música. La [pantalla de fin de partida](../../../docs/fin-de-partida.png) muestra el tiempo, el recorrido y sus plumas. Permite reintentar o volver al menú. La derrota queda fuera de toda clasificación y conserva las marcas anteriores. La señal final respeta el silencio y se corta al salir del resultado.

### Entidades principales

| Entidad | Datos y duración |
| --- | --- |
| Ave | Nombre, título, texto educativo e índice de ilustración. Una por intento. |
| Intento | Modo, nivel, vidas en Plataformas, plumas pendientes, último apoyo si corresponde, ave elegida, posición, dirección, tiempo activo, próxima aparición, obstáculos y estado final. Solo existe en memoria. |
| Residuo | Tipo, borde, tamaño, posición, velocidad por eje y tiempo de aviso. Desaparece al salir o reiniciar. |
| Resultado | Segundos con dos decimales. La clasificación web añade un nombre opcional al guardar. |
| Preferencias | Selección de ave y sonido. Web local cuando es posible. En escritorio duran la sesión. |
| Fotografía | Archivo, título, descripción alternativa, autor, original y dimensiones. La galería aplica una licencia común. |

<a id="aceptacion"></a>

## 3. Criterios de aceptación de la base

Cada fila describe un resultado que debe conservarse al modificar el proyecto. Las comprobaciones funcionales se distinguen de la revisión de este documento.

| Criterio | Comprobación observable | Requisitos |
| --- | --- | --- |
| CE01 | Desde la portada, una acción abre el selector sin iniciar el reloj. Se pueden consultar tres fotos acreditadas y dos fuentes institucionales. | RF01 |
| CE02 | Las tres aves están disponibles desde el primer uso. En Vuelo, elegir otra cambia el aspecto sin conceder ventaja de velocidad ni resistencia. | RF02, RF05 |
| CE03 | Tras la cuenta inicial de 3 segundos el reloj parte de cero. Un aviso no provoca derrota y el primer choque real termina el vuelo. | RF03, RF05 |
| CE04 | Una pausa de 5 segundos suma cero segundos de vuelo. Volver a la ventana mantiene la pausa hasta elegir Continuar. | RF06 |
| CE05 | Con sonido, iniciar y reintentar reproducen la pista desde cero. Continuar conserva la posición. Con silencio, repetir no produce sonido. | RF07 |
| CE06 | En Vuelo, con marcas de 60, 50, 40, 30 y 20 segundos, otro 20 no entra y 21 sustituye al último. Borrar la lista mantiene el récord de 60 si no había uno superior. | RF08 |
| CE07 | La portada permite entrar al juego con teclado o toque a 320, 390, 768 y 1440 px de ancho sin desplazamiento horizontal. | RF04, RF09 |
| CE08 | Sin red se puede jugar desde los dos HTML contiguos y desde la aplicación de escritorio instalada. La mejor marca de una edición no sustituye la de otra. | RF03, RF08 |
| CE09 | Se pueden completar los tres recorridos. Una caída conserva las plumas y una meta incompleta permite volver. El mejor tiempo de Plataformas no modifica Vuelo. | RF03, RF08, RF10 |
| CE10 | El dash horizontal del pato recorre 138 unidades sin obstáculos en 0,15 s. El segundo salto y el planeo se activan una vez por salto. En Vuelo no se muestran ni se aplican. | RF04, RF11 |
| CE11 | Se pueden recorrer los tres mapas de ida y vuelta. Los impactos conservan las plumas, el aro limita los impactos consecutivos y las marcas cortas se mantienen separadas. | RF10, RF12 |
| CE12 | El dash de la garza y de Vuelo mantiene su distancia en las diagonales. Se comprueban el techo, el choque, el hundimiento, la vuelta a un apoyo estable y el gesto táctil. | RF13 |
| CE13 | Tras un golpe y dos caídas quedan cero corazones. La derrota conserva el récord, detiene la música y ofrece un reintento con tres vidas. Vuelo mantiene el primer choque como final. | RF07, RF08, RF14 |

## 4. Alcance y supuestos

El proyecto se dirige a personas que quieren partidas breves o conocer el humedal. La base cubre un jugador, controles locales, una arena de vuelo, tres recorridos de plataformas, tres personajes y cinco clases de residuo. La web es la primera plataforma para diseñar y probar cambios. El escritorio comparte el reto y mantiene su interfaz propia.

Quedan fuera del producto actual el multijugador, cuentas, sincronización en la nube, clasificación mundial, campañas, creación de mapas, recolección de basura y monetización. Una ampliación futura se especifica en una entrega nueva. El modo de práctica citado en el índice de Spec Kit es solo un ejemplo.

<a id="tecnologias"></a>

## 5. Tecnologías que se mantienen

Las versiones describen la instalación de referencia revisada. Los manifiestos fijan las dependencias directas. La tabla distingue herramientas de desarrollo de lo necesario para jugar.

| Capa | Base actual | Responsabilidad |
| --- | --- | --- |
| Servidor y exportador | Python 3.12.10, Flask 3.1.3, Jinja2 3.1.6 | Componer HTML con datos locales, servir recursos y exportar las dos páginas. Jinja2 llega con Flask. |
| Navegador | HTML semántico, CSS adaptable, JavaScript en módulos ES, mapa de importación, Canvas 2D y audio HTML | Interfaz, entrada, simulación, dibujo, audio y guardado local. No requiere un servidor de partidas. |
| Computadora | Python y pygame-ce 2.5.8, importado como `pygame` | Ventana, eventos, superficies, reloj y mezclador de audio. |
| Datos | JSON, almacenamiento local del navegador y archivo de texto | Reglas y contenidos compartidos. Récords separados. Sin base de datos remota. |
| Pruebas | `unittest`, cliente de Flask, Node.js 24.19.0 con `node:test`, Playwright 1.65.2 y Chromium | Pruebas de simulación, audio, rutas, exportación y navegación. Node.js se usa para las pruebas de JavaScript. |
| Especificaciones | GitHub Spec Kit 1.6.0 con integración Codex y scripts Python | Constitución, especificaciones numeradas y verificación de entregas. |

Las versiones y los comandos se pueden consultar en las [dependencias de ejecución](../../../requirements.txt), las [herramientas de desarrollo](../../../requirements-dev.txt), las [pruebas de JavaScript](../../../package.json) y la [configuración de Spec Kit](../../.specify/init-options.json). La [versión del CLI](../../requirements.txt) se instala con las herramientas de desarrollo.

<a id="arquitectura"></a>

## 6. Arquitectura y límites de componentes

### Vista general

El código de producto vive en el paquete [pantano/](../../../pantano/). Se organiza por edición. Cada edición usa los [recursos comunes](../../../pantano/assets/) y sus propios módulos. La web puede funcionar sin cargar Pygame. El escritorio se ejecuta sin importar Flask.

```mermaid
flowchart TD
    CLI["app.py"] --> Web["pantano/web · create_app"]
    CLI --> Window["pantano/desktop · window.py"]
    Window --> Desktop["game.py · partida"]
    Shared["pantano/resources.py · reglas y rutas"] --> Web
    Shared --> Desktop
    Web --> Pages["pages.py · vistas Jinja"]
    Views["templates y static · componentes, JS, CSS y fotos"] --> Pages
    Pages --> HTTP["Servidor · /, /game y /home"]
    Pages --> Export["export.py · dist/Inicio.html y dist/Jugar.html"]
    HTTP --> Browser["Navegador · Canvas 2D y audio"]
    Export --> Browser
    Browser --> Storage["Preferencias, récord y cinco marcas locales"]
    Desktop --> Scene["scene.py · pantallas, controles y dibujo"]
    Desktop --> Record["records.py · data/record.txt"]
    Assets["pantano/assets · juego.json, arte, música y fuentes"] --> Shared
```

**Reglas de dependencia**

1. [resources.py](../../../pantano/resources.py) resuelve las rutas desde el paquete y lee `juego.json`. Las dos ediciones reciben copias independientes de los mismos parámetros.
2. La simulación recibe tiempo y entrada. El dibujo consulta el estado. Los cambios de partida coordinan el audio y el guardado. Las pruebas de movimiento pueden ejecutarse sin navegador ni ventana.
3. Los recursos accesibles por HTTP proceden de `pantano/assets/` y `pantano/web/static/`. Los datos personales, el código Python, el archivo de 2024 y [Spec Kit](../../README.md) quedan fuera de esos directorios.
4. El navegador ejecuta la simulación en JavaScript y el escritorio en Python. Al cambiar una fórmula de movimiento o colisión hay que revisar ambos motores y sus pruebas. Los puntajes permanecen en el dispositivo.

La [investigación de arquitectura](../002-organizar-proyecto/research.md) explica la disposición del paquete y el uso de una fábrica de aplicaciones Flask.

### Rutas y composición web

| Entrada | Responsabilidad |
| --- | --- |
| [app.py](../../../app.py) | Sin opciones inicia Flask. También admite `flask run`. `--escritorio` abre Pygame. `--exportar` crea `dist/` si hace falta y actualiza allí los dos HTML. |
| [Fábrica web](../../../pantano/web/__init__.py) | `create_app()` carga las reglas y los créditos por instancia. Registra el Blueprint de páginas. |
| [pages.py](../../../pantano/web/pages.py) | Compone portada, selector y guía. Mantiene las URL públicas y resuelve el directorio de cada recurso. |
| [export.py](../../../pantano/web/export.py) | Reutiliza las vistas, incrusta los recursos y la licencia de la fuente, y enlaza las dos páginas con rutas relativas. |
| [Portada](../../../pantano/web/templates/landing.html) | Compone cabecera, presentación, [escenas de juego](../../../pantano/web/templates/components/how.html), refugio y galería. [landing.js](../../../pantano/web/static/js/landing.js) controla menú compacto y fotos. [landing.css](../../../pantano/web/static/css/landing.css) define la base y [landing/](../../../pantano/web/static/css/landing/) agrupa presentación, contenido y adaptación a pantalla. |
| [Página de juego](../../../pantano/web/templates/index.html) | Compone fondo, audio, lienzo, indicadores, [selector](../../../pantano/web/templates/game/menu.html) y [diálogos](../../../pantano/web/templates/game/dialogs.html). [style.css](../../../pantano/web/static/css/style.css) define la base. [game/](../../../pantano/web/static/css/game/) separa menú, paneles y adaptación a pantalla. |
| [Componentes compartidos](../../../pantano/web/templates/components/) | `head.html` aporta metadatos y fuente, `icons.html` los símbolos, `ui.html` las macros y `gallery.html` las fotografías con créditos. |

La ruta `/home` abre la guía con «Sobre el juego» desplegado. El enlace portátil `Jugar.html#guia` abre la guía. `/static/` entrega los recursos del proyecto. No hay una API de puntuaciones. Los archivos exportados son salidas generadas y se regeneran desde las fuentes.

### Tamaño y responsabilidades

La [constitución](../../.specify/memory/constitution.md) fija **100 líneas físicas como máximo por archivo** de código propio. El límite incluye comentarios y líneas en blanco. Para dividir un módulo, identificar primero la decisión que puede cambiar por separado. Por ejemplo, el orden de las marcas pertenece al almacenamiento y el dibujo de la lista a la presentación. Evitar acortar el código juntando instrucciones.

[La prueba de tamaño](../../../tests/test_code_size.py) cubre Python, JavaScript, CSS, plantillas y pruebas en todo el proyecto. Omite `dist/Inicio.html` y `dist/Jugar.html`, dependencias, herramientas administradas por Spec Kit, cachés y archivo histórico. [La guía de la 003](../003-modularizar-codigo/quickstart.md) muestra cómo comprobarlo.

Los módulos de juego usan nombres `#game/nombre`. Al crear uno, registrarlo en `GAME_MODULES` de [pages.py](../../../pantano/web/pages.py) para que la misma importación funcione con servidor y con archivos locales. [package.json](../../../package.json) resuelve esos nombres en Node.js. Las plantillas cargan las hojas de estilo en orden, con las reglas adaptables al final.

### Ciclo de ejecución

| Función | Web | Computadora |
| --- | --- | --- |
| Arrancar | [main.js](../../../pantano/web/static/js/main.js) conecta los componentes, carga imágenes y habilita el juego. | [window.py](../../../pantano/desktop/window.py) abre la ventana, controla el reloj y libera Pygame al salir. |
| Coordinar estados | [session.js](../../../pantano/web/static/js/session.js) controla el intento, la cuenta regresiva, la pausa, los fotogramas y el reintento. | [game.py](../../../pantano/desktop/game.py) coordina las transiciones, el audio y el resultado. |
| Interpretar la entrada | [menu.js](../../../pantano/web/static/js/menu.js) gestiona selección y atajos. [controls.js](../../../pantano/web/static/js/controls.js) traduce teclas y puntero durante el vuelo. | [controls.py](../../../pantano/desktop/controls.py) asocia cada tecla a una acción según el estado y convierte el ratón en dirección. |
| Simular | [flight.js](../../../pantano/web/static/js/flight.js) mueve el ave y regula la dificultad. [hazards.js](../../../pantano/web/static/js/hazards.js) crea, desplaza y comprueba los residuos. | [flight.py](../../../pantano/desktop/flight.py) coordina el avance. [hazards.py](../../../pantano/desktop/hazards.py) resuelve avisos, trayectorias y colisiones sin depender de Pygame. |
| Dibujar | [scene.js](../../../pantano/web/static/js/scene.js) dibuja aves y residuos. [view.js](../../../pantano/web/static/js/view.js) actualiza indicadores, avisos y pantalla completa. | [scene.py](../../../pantano/desktop/scene.py) compone cada pantalla con [widgets.py](../../../pantano/desktop/widgets.py) para textos, botones y escalado, y [sprites.py](../../../pantano/desktop/sprites.py) para aves, avisos y residuos. |
| Dash y apoyos frágiles | [dash.js](../../../pantano/web/static/js/dash.js), [touch.js](../../../pantano/web/static/js/touch.js), [dashView.js](../../../pantano/web/static/js/dashView.js) y [supports.js](../../../pantano/web/static/js/supports.js) | [dash.py](../../../pantano/desktop/dash.py), [dash_view.py](../../../pantano/desktop/dash_view.py) y [supports.py](../../../pantano/desktop/supports.py) |
| Habilidades y señales visuales | [movement.js](../../../pantano/web/static/js/movement.js) y [platformFx.js](../../../pantano/web/static/js/platformFx.js) | [movement.py](../../../pantano/desktop/movement.py) y [platform_fx.py](../../../pantano/desktop/platform_fx.py) |
| Enemigos, orientación y cámara | [route.js](../../../pantano/web/static/js/route.js) y [routeView.js](../../../pantano/web/static/js/routeView.js) | [route.py](../../../pantano/desktop/route.py) y [route_view.py](../../../pantano/desktop/route_view.py) |
| Simular y dibujar plataformas | [platforms.js](../../../pantano/web/static/js/platforms.js) y [platformScene.js](../../../pantano/web/static/js/platformScene.js). | [platforms.py](../../../pantano/desktop/platforms.py) y [platform_scene.py](../../../pantano/desktop/platform_scene.py). |
| Mostrar tiempo y nivel | [clock.js](../../../pantano/web/static/js/clock.js) actualiza los dígitos y la barra desde el tiempo del motor. | [clock.py](../../../pantano/desktop/clock.py) dibuja el cronómetro con las etapas de [world.py](../../../pantano/desktop/world.py). |
| Gestionar la pista | [music.js](../../../pantano/web/static/js/music.js) controla una pista y descarta respuestas de reproducción obsoletas. | [music.py](../../../pantano/desktop/music.py) distingue iniciar, pausar, continuar, detener y silenciar el mezclador. |
| Conservar resultados | [records.js](../../../pantano/web/static/js/records.js) valida, ordena y guarda. [scoreboard.js](../../../pantano/web/static/js/scoreboard.js) presenta el resultado, el formulario y la clasificación. | [records.py](../../../pantano/desktop/records.py) lee y escribe la mejor marca de cada modo en archivos independientes. |

En cada paso de vuelo se lee la entrada, se actualiza el mundo, se dibuja y se procesa el posible fin del intento. Los motores subdividen el tiempo en pasos de hasta 1/120 s. La web usa `requestAnimationFrame` y pausa si el intervalo supera 0,5 s. El escritorio limita el bucle a 60 fotogramas por segundo y el avance de cada vuelta a 0,1 s.

### Guardado y compatibilidad

| Dato | Formato | Tratamiento |
| --- | --- | --- |
| `record` | Segundos no negativos con centésimas | Se conserva la clave de 2024. Al cargar se toma el mayor valor válido entre el récord y la mejor fila. |
| `scores` | Lista de objetos con `name` y `score` | Se descartan filas inválidas, se ordenan de mayor a menor y se conservan cinco. |
| `platforms.tide.record` y `platforms.tide.scores` | Segundos positivos y lista de tiempos con nombre | Menor tiempo y cinco recorridos más rápidos. |
| `bird` y `sound` | Índice de ave y valor booleano | Se valida la selección. Sin preferencias válidas se usa la garza y el sonido queda habilitado. |
| `data/record.txt` y `data/plataformas-marea.txt` | Segundos en texto, enteros o con decimales | Se guarda solo una mejora. Si falla la escritura, el nuevo valor se conserva en la sesión. |

Las antiguas rutas cortas conservan sus datos en `platforms.record`, `platforms.scores` y `data/plataformas.txt`. Las rutas de la 008 mantienen `platforms.long.record`, `platforms.long.scores` y `data/plataformas-largas.txt`. Las versiones 009 y 010 conservan sus marcas en `platforms.challenge.record`, `platforms.challenge.scores` y `data/plataformas-desafio.txt`. La 011 guarda aparte las partidas con jefe final.

En web las claves pertenecen al almacenamiento local del perfil y origen. Cambiar de dominio, dirección o puerto puede mostrar otros resultados. La persistencia de los HTML abiertos como archivos depende del navegador. La partida en curso no se guarda al cerrar.

<a id="parametros"></a>

## 7. Parámetros y diferencias de simulación

La referencia editable es [pantano/assets/juego.json](../../../pantano/assets/juego.json). Las distancias representan unidades del mundo de juego. El tamaño en píxeles depende del dispositivo.

| Clave | Valor actual | Interpretación |
| --- | ---: | --- |
| `shortSide` | 600 | Lado corto del área web y altura de vuelo de escritorio. |
| `birdSize` | 88 | Lado de la imagen del ave. Su centro mantiene 44 unidades de margen. |
| `birdRadius` | 23 | Radio de colisión del ave. |
| `speed` | 360 | Velocidad máxima del ave en unidades por segundo. |
| `countdown` | 3 | Segundos de preparación inicial. |
| `warning` | 0,75 | Segundos de aviso antes de activar un residuo. |
| `rampSeconds` | 100 | Tiempo activo hasta alcanzar la dificultad máxima. |
| `spawnInterval` | 1,35 | Intervalo inicial entre apariciones, en segundos. |
| `minInterval` | 0,72 | Intervalo mínimo entre apariciones, en segundos. |
| `hazardSpeed` | 165 | Velocidad base de los residuos. |
| `hazardSize` | 68 | Tamaño nominal de los residuos. |
| `maxHazards` | 7 | Límite de objetos simultáneos, incluidos avisos. |
| `speedGain` y `speedVariation` | 0,45 y 0,18 | Incremento máximo y variación aleatoria de velocidad. |

### Catálogo común y progresión

| Objeto | Desde | Tamaño | Factor de velocidad | Radio sobre el tamaño |
| --- | ---: | ---: | ---: | ---: |
| Llanta | Inicio | 68 | 1,00 | 0,37 |
| Bolsa | Inicio | 68 | 0,95 | 0,36 |
| Botella | 15 s | 65 | 1,12 | 0,26 |
| Lata | 35 s | 56 | 1,22 | 0,31 |
| Bidón | 60 s | 86 | 0,84 | 0,36 |

- **Dificultad.** Para `t` segundos activos, `d = min(1, t / 100)`. El intervalo entre avisos es `1,35 − 0,63 × d` segundos. A los 50 segundos vale 1,035 s. Desde los 100 segundos vale 0,72 s. Si se alcanza el límite se omite ese turno sin acumular apariciones.
- **Velocidad.** Cada objeto recibe `165 × (1 + 0,45 × d + 0,18 × u) × factor` unidades por segundo, con `u` aleatorio entre 0 y 1. La lata es la más rápida y el bidón el más lento.
- **Selección y dirección.** El catálogo `hazards` se ordena por `at`. Tras el estreno de cada tipo se sortea entre los disponibles con igual probabilidad. Los cuatro bordes son equiprobables. El 42 % se dirige a la posición del ave al aparecer. El resto apunta hasta un 28 % del ancho y alto alrededor de esa posición.
- **Colisión.** Hay impacto si la distancia entre centros es menor que `23 + tamaño × radius`. El aviso queda excluido. Los dos motores redondean el tamaño nominal multiplicado por `scale`.
- **Escala.** El área web se adapta al espacio bajo los indicadores. El escritorio mantiene 1080 × 600 unidades de vuelo y 80 adicionales para los indicadores.

## 8. Recursos visuales, sonido y procedencia

- [Arte](../../../pantano/assets/art/) contiene los dos paisajes, el título SVG y su copia PNG para Pygame, el icono, cinco residuos SVG, el islote, el manchón de aceite, la pluma y la bandera. [Notas del arte](../../../docs/arte.txt) registra cómo se prepararon.
- La [hoja de aves](../../../pantano/assets/art/aves.png) mide 1536 × 1024. Sus tres columnas corresponden a garza, pato y pelícano. Las dos filas indican alas arriba y abajo. Cada celda mide 512 × 512 y en Vuelo la animación alterna cinco veces por segundo. En Plataformas el ave mantiene una pose fija al posarse y alterna seis veces por segundo al saltar. El orden también identifica la selección guardada.
- [Créditos fotográficos](../../../pantano/web/static/photos/creditos.json) vincula cada original con su copia local. Las imágenes son de Techylm, Josue Hermoza y DamarisTS bajo [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). La fuente Jersey 10 tiene su propia [licencia OFL](../../../pantano/assets/fonts/OFL.txt).
- La [carpeta de audio](../../../pantano/assets/audio/) incluye siete efectos WAV en mono a 24 kHz. Los dibujos compartidos [vida.svg](../../../pantano/assets/art/vida.svg) y [derrota.svg](../../../pantano/assets/art/derrota.svg) indican la salud y el resultado.
- [humedal.mp3](../../../pantano/assets/audio/humedal.mp3) procede del juego original. Ambas ediciones usan reproducción en bucle a volumen inicial de 0,24. La autorización de redistribución de la pista queda por verificar antes de publicar.

<a id="mantenimiento"></a>

## 9. Uso de esta base en futuras entregas

La [constitución](../../.specify/memory/constitution.md) establece los principios duraderos. Esta **000** explica el producto que existe y las decisiones técnicas que se mantienen. La [001](../001-portada-audio/spec.md) registra el cambio de portada y audio. La [002](../002-organizar-proyecto/spec.md) reúne el flujo de especificaciones bajo `specify/` y organiza las dos ediciones. La [003](../003-modularizar-codigo/spec.md) divide el código por responsabilidad y añade el límite de líneas. La [004](../004-distribuir-html/spec.md) reúne las dos páginas portátiles en `dist/`. La [005](../005-cronometro-progresion/spec.md) añade el cronómetro y los niveles de dificultad. La [006](../006-modo-plataformas/spec.md) agrega el modo de plataformas. La [007](../007-habilidades-plataformas/spec.md) añade habilidades por ave y ajustes de salto. La [008](../008-rutas-y-enemigos/spec.md) amplía los recorridos y añade enemigos y orientación. La [009](../009-dash-y-desafio/spec.md) amplía el desafío, separa los controles e incorpora el dash direccional. La [010](../010-identidad-y-experiencia/spec.md) reorganiza la portada y los selectores, adapta la ayuda al dispositivo y unifica la presentación. La [011](../011-movimiento-y-amenazas/spec.md) incorpora movimiento por capas, sonidos, peligros y jefe final. La [012](../012-precision-habilidades/spec.md) afina trayectorias, dirección de los impulsos, salto y planeo. La [013](../013-vidas-y-sonido/spec.md) incorpora vidas, efectos de audio y fin de partida en Plataformas. El kit propone el siguiente número al crear cada entrega.

| Si cambia… | Revisar conjuntamente |
| --- | --- |
| Una regla o habilidad | Parámetros comunes, ambos motores, instrucciones, casos de colisión y efecto sobre los tiempos guardados. |
| Un personaje | Índices persistidos, orden de la hoja, retratos, portada, guía, menú de escritorio y pruebas de selección. |
| Una página o un recurso | Rutas, componentes, enlaces locales, créditos y exportación de los dos HTML. |
| La música, pausa o persistencia | Transiciones de ambas ediciones, reintento, silencio, pérdida de foco y compatibilidad con datos anteriores. |
| Una tecnología o dependencia | Motivo y alternativa en la entrega correspondiente, manifiestos, arquitectura de esta base y guía de arranque. |

Al integrar un cambio, actualizar aquí el comportamiento vigente y mantener en su especificación numerada la razón del cambio. Los documentos de referencia son el [índice de Spec Kit](../../README.md), los [comandos de ejecución y pruebas](../../../README.md), las [fuentes de portada y audio](../001-portada-audio/research.md) y las [decisiones de arquitectura](../002-organizar-proyecto/research.md).

Las [pruebas JavaScript](../../../tests/game.test.js) cubren motor web, guardado y audio. Las pruebas de [web](../../../tests/test_web.py) cubren rutas, aislamiento y exportación. Las de escritorio cubren [controles y partida](../../../tests/test_desktop.py), [simulación](../../../tests/test_flight.py), [audio](../../../tests/test_music.py) y [guardado](../../../tests/test_records.py). El [recorrido en Chromium](../../../tests/browser_flow.py) conecta portada, galería, controles y música con y sin servidor. La [configuración de VS Code](../../../.vscode/launch.json) ofrece los dos arranques y la exportación. La copia local de 2024 en `archivo/original-2024/` sirve de referencia histórica y queda fuera de la ejecución.
