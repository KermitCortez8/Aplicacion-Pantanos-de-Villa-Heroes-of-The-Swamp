# Plan de la entrega 013

- Declarar `platforms.lives` en [juego.json](../../../pantano/assets/juego.json). Inicializar el contador al crear el intento. Mantenerlo al cambiar de recorrido o reaparecer.
- Resolver daño y agua en una sola rama por paso de simulación. Mantener las reglas de apoyo, plumas, escudo y trampas. Usar el estado final y las vidas para distinguir derrota de victoria.
- Mostrar los mismos corazones SVG en ambas ediciones. En la web, anunciar la cantidad al cambiar y ajustar el espacio del cronómetro en pantallas pequeñas. En escritorio, reutilizar los botones del panel de resultados.
- Interrumpir el guardado antes de calcular récords en una derrota. Reutilizar los atajos de resultado, el reinicio del audio y el selector de modo.
- Reproducir los efectos finales después de detener la música. Cancelar los sonidos pendientes al salir o reintentar. Usar PCM mono de 24 kHz y empaquetarlo también sin conexión.
- Validar el recorrido ganador previo, las pérdidas de vida y el reinicio en los tres formatos de distribución. Mantener el límite de 100 líneas por archivo propio.
