# SPEC 012 · Precisión de habilidades

**Fecha** 23 de diciembre de 2026 · **Base** [SPEC 000](../000-base-proyecto/spec.md)

## Objetivo

Conseguir que el ave responda a la dirección elegida al pulsar y mantenga la misma trayectoria en espacio libre con diferentes frecuencias de actualización. Las distancias nominales, velocidades, cargas y tiempos de recarga se conservan.

## Historias y criterios de aceptación

1. **P1 · Apuntar el dash.** El vector usado al pulsar con una dirección se mantiene al soltar la tecla. En web, un gesto de al menos 9 píxeles muestra una guía. Si vuelve al origen y se suelta, se cancela. Un toque breve conserva el impulso normal. Una desviación de hasta 6° de un eje o una diagonal se corrige. Otros ángulos quedan libres.
2. **P1 · Encadenar movimientos.** Un impulso solicitado hasta 90 ms antes de quedar disponible puede ejecutarse al recuperar la carga. Se conserva la dirección. Una solicitud antigua, una pausa, la red o una reaparición descartan las órdenes pendientes.
3. **P1 · Saltar con la garza.** Durante los últimos 90 ms de su dash se puede preparar el segundo salto. Un segundo salto temprano mantiene como mínimo la velocidad ascendente que ya llevaba. Apuntar directamente al suelo estando apoyado no gasta carga.
4. **P1 · Dirigir al pato.** El dash recorre 138 unidades en horizontal en 0,15 s si no hay obstáculos. Un cambio de dirección posterior a la pulsación no invierte el avance durante el impulso.
5. **P1 · Aterrizar con el pelícano.** Se puede preparar Planeo durante el ascenso. Sus 0,9 s empiezan al descender. C o Bajar permite cerrarlo antes. Una vez desplegado, requiere volver a aterrizar para recuperarlo.

## Límites

La guía indica el alcance respecto a los apoyos y bordes. No predice impactos con enemigos. Las colisiones y la protección conservan sus reglas. No se agregan teclas ni se modifica la clasificación.
