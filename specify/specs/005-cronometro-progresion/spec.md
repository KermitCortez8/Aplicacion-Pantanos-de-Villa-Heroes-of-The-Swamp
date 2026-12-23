# SPEC 005 · Cronómetro y dificultad progresiva

**Fecha** 15 de diciembre de 2026 · [Base del producto](../000-base-proyecto/spec.md)

## Historias y aceptación

**HU01 · Medir el vuelo · P1.** El jugador quiere distinguir intentos que antes empataban en el mismo segundo. El reloj muestra minutos, segundos y centésimas. El valor solo avanza en vuelo activo y coincide al pausar, chocar, guardar o consultar el récord. Un nuevo intento parte de cero. Un récord previo de 65 segundos se lee como 01:05.00.

**HU02 · Tener nuevos retos · P1.** El jugador comienza con llantas y bolsas. Al alcanzar 15, 35 y 60 segundos entra en juego un tipo nuevo de residuo. La primera aparición disponible tras cada umbral presenta el nuevo objeto con su aviso. El nivel y la barra de avance deben poder leerse sin ocultar el vuelo.

## Requisitos y límites

- **RF01** Conservar los resultados anteriores y distinguir los nuevos hasta la centésima en las dos ediciones.
- **RF02** Introducir botella, lata y bidón con siluetas, tamaños y velocidades diferenciados. Mantener la trayectoria previsible y el aviso previo.
- **RF03** Aumentar gradualmente la rapidez y la frecuencia, con límites de velocidad y cantidad. Evitar ráfagas al cambiar de nivel y al reanudar.

## Criterios de éxito

El reloj pasa de 00:59.99 a 01:00.00. Las pausas no suman tiempo ni dificultad. Se verifican los tres umbrales, la presencia de los cinco objetos, el límite de siete simultáneos y el reinicio. Se mantiene la clasificación de cinco tiempos, la música y el acceso sin conexión.
