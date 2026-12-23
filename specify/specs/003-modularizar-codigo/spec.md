# SPEC 003 · Código organizado por responsabilidad

**Estado** Implementada y verificada · **Fecha** 15 de diciembre de 2026 · **Solicitud** Reducir la complejidad y limitar el tamaño de los archivos.

## Historias de usuario

### HU01 · Encontrar qué cambiar · P1

Quien mantiene el juego quiere localizar los controles, la partida, el dibujo y los resultados por separado. La persona que ajusta la portada o el menú necesita identificar los estilos de esa sección.

**Aceptación.** Al consultar el mapa de la 000 se identifica una ubicación concreta para cada tarea. Un cambio en los botones de puntajes se puede hacer sin tocar el cálculo de colisiones.

### HU02 · Detectar archivos demasiado grandes · P1

Quien añade código quiere que las pruebas le avisen si un archivo supera las 100 líneas. Con 100 debe pasar. Con 101 debe fallar e indicar ruta y cantidad.

**Casos límite.** Contar comentarios, espacios en blanco y una línea final sin salto. Los archivos distribuidos, herramientas de terceros y la copia histórica no deben generar falsos positivos.

### HU03 · Seguir jugando · P1

El jugador debe poder elegir un ave, iniciar, pausar, continuar, registrar la marca y reintentar manteniendo las mismas reglas de juego y de sonido.

**Aceptación.** La web servida y los HTML sin red conservan el recorrido. La edición de escritorio sigue respondiendo a teclado y ratón.

## Requisitos y resultados medibles

| Requisito | Comprobación |
| --- | --- |
| RF01 · Dividir por responsabilidad y mantener la legibilidad | CE01 · Todos los archivos propios de código, estilos, plantillas y pruebas tienen como máximo 100 líneas físicas. |
| RF02 · Hacer cumplir la regla en futuros cambios | CE02 · Se prueban los valores 100 y 101 y las exclusiones documentadas. |
| RF03 · Conservar el comportamiento | CE03 · Pasan las pruebas de ambas ediciones y se comparan portada, menú y estados de escritorio con las vistas anteriores. |

## Límites

El límite es una convención local de mantenimiento. Se conserva la jugabilidad, el registro de 2024, las rutas y los accesos portátiles. La [base](../000-base-proyecto/spec.md) sigue describiendo el producto vigente.
