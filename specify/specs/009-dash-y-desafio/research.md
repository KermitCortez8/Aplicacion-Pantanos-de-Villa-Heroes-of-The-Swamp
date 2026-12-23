# Decisiones del desafío

El [diseño de la 008](../008-rutas-y-enemigos/research.md) permitía detenerse indefinidamente en cualquier islote. Se añaden 24 apoyos y 7 enemigos al total anterior y se introduce un tiempo de decisión en 15 apoyos. Se puede volver por una pluma cuando el islote emerge de nuevo. El último apoyo estable se conserva para que el jugador pueda recuperar el control después de una caída.

El dash de la garza y el de Vuelo comparten la misma distancia y la normalización del vector. El impulso de 1050 unidades por segundo durante 0,16 s recorre 168 unidades sin obstáculos. Los motores subdividen los fotogramas y comprueban las colisiones mientras el ave se desplaza. El impulso horizontal del pato conserva su ascenso y su recarga más corta. El pelícano controla la caída.

La web conserva la [captura de punteros de la 006](../006-modo-plataformas/research.md) para que el dedo pueda salir del botón al apuntar. Un gesto inferior a nueve píxeles usa la dirección de movimiento o la mirada. Los gestos más largos usan el ángulo de arrastre. En el teclado, W y la flecha superior permiten apuntar hacia arriba con la garza y Espacio mantiene el salto independiente.

La clasificación de las rutas de 84 islotes comienza vacía. El antiguo almacenamiento de la 006 y la 008 se conserva. Vuelo mantiene su objetivo de supervivencia y sus marcas históricas.
