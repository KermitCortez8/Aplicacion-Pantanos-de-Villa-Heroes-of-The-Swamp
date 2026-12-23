# Decisiones del modo de plataformas

## Entrada

Cada pulsación de salto debe tener un único efecto. El controlador ignora la [repetición de teclas de KeyboardEvent](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/repeat) y mantiene las direcciones pulsadas aparte. En pantallas táctiles, la [captura del puntero](https://developer.mozilla.org/en-US/docs/Web/API/Element/setPointerCapture) permite mantener una dirección con un dedo mientras se salta con otro. Cada identificador se libera al terminar o cancelar el gesto. Una pausa también limpia la entrada.

## Modelo de movimiento

El ancho y el alto del mapa permanecen constantes para que la distancia del salto se conserve al girar la pantalla. Las dos ediciones leen los mismos parámetros de [juego.json](../../../pantano/assets/juego.json). El impulso de 680 y la gravedad de 1700 permiten subir unos 136 puntos en el modelo continuo. La simulación se subdivide en pasos de hasta 1/120 s. El ascenso atraviesa las plataformas y el descenso comprueba si los pies cruzaron la superficie durante el paso.

La tolerancia de 100 ms tras salir del borde y la reserva de 130 ms al pulsar antes del aterrizaje son decisiones de diseño del juego. Las pruebas comprueban la ruta completa a 30, 60 y 144 fotogramas por segundo.

## Persistencia

Los tiempos de supervivencia se ordenan de mayor a menor. Los tiempos de recorridos completos se ordenan de menor a mayor. Cada modo conserva su récord y su propia lista web. Las marcas originales se leen sin migraciones y el escritorio no guarda nombres.
