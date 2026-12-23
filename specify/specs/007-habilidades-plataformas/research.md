# Criterios de diseño y referencias

**Entrada.** Reutilizamos la [investigación de controles de la 006](../006-modo-plataformas/research.md). La [repetición de teclado](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/repeat) se descarta para evitar que mantener X o Mayús dispare otra habilidad al aterrizar. Un identificador de contacto independiente permite [capturar el puntero](https://developer.mozilla.org/en-US/docs/Web/API/Element/setPointerCapture) de cada botón.

**Movimiento.** Los parámetros de equilibrio son decisiones del proyecto. Un dash de 0,15 s a 920 unidades por segundo recorre 138 unidades. Permite corregir un salto corto sin atravesar por sí solo un recorrido. La distancia horizontal se calcula con la fracción de tiempo activa incluso si la última actualización supera el final del impulso. Se conserva el ascenso y se frena la caída. Una carga aérea por salto limita el alcance. El pelícano planea durante un periodo corto y la garza recupera altura con un segundo impulso.

**Compatibilidad.** La gravedad se reduce cerca del punto más alto del salto para dar tiempo a una corrección horizontal. Los recorridos siguen siendo superables con controles básicos. Las tres aves comparten la clasificación de Plataformas y se conservan las marcas anteriores. Por ello pueden convivir tiempos obtenidos antes y después del ajuste de movimiento.
