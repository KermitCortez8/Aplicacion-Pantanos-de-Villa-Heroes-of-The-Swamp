# SPEC 002 · Organización del proyecto

**Entrega** 002-organizar-proyecto · 15 de diciembre de 2026  
**Estado** Implementada y verificada  
**Solicitud** Reunir el desarrollo guiado por especificaciones en `specify/`, ordenar el juego y fundamentar su arquitectura con fuentes externas.

## Escenarios de usuario y pruebas

### HU01 · Localizar una decisión · P1

Quien se incorpora al proyecto necesita un solo lugar donde consultar las reglas, sus motivos y el siguiente cambio. Es la prioridad porque una entrega nueva debe poder partir de la base vigente.

**Prueba independiente.** Desde el índice de `specify/`, abrir la base, la constitución y las entregas. Consultar la siguiente numeración sin crear otra entrega.

1. Dada la carpeta del juego, al abrir el índice se llega directamente a la 000 y al historial.
2. Dadas las entregas 000 a 002, al preparar el siguiente cambio se propone 003 y las entregas previas quedan intactas.

### HU02 · Seguir jugando · P1

El jugador quiere conservar los accesos a la portada y sus marcas. Perder el progreso impediría aceptar la reorganización.

**Prueba independiente.** Abrir portada, guía y partida con servidor y sin conexión. Abrir el menú nativo con una marca conocida.

1. Al iniciar, pausar, perder y reintentar, la música y el tiempo siguen las reglas de la 000.
2. Al abrir el juego de computadora se recupera la marca anterior. Si aún no existe, se empieza en cero y se guarda la primera mejora.

### HU03 · Encontrar dónde hacer un cambio · P2

Quien mantiene el juego quiere distinguir las reglas comunes, cada edición y los datos de los jugadores para modificar solo lo necesario.

**Prueba independiente.** Seguir el mapa de la 000 para ubicar el intervalo de obstáculos, la galería, el guardado de escritorio y las pruebas.

1. Al buscar la velocidad del ave se identifica una única configuración para ambas ediciones.
2. Al buscar cómo actualizar la portada se encuentran sus fuentes, los pasos de regeneración y la comprobación sin conexión.

### Casos límite

- La ausencia de una selección local no impide consultar o elegir una entrega existente.
- Sin acceso de escritura, el jugador conserva la mejor marca durante la sesión.
- Un visitante que solicita archivos de trabajo o marcas privadas desde la web recibe una respuesta de recurso inexistente.

## Requisitos

### Requisitos funcionales

- **RF01** Reunir en `specify/` las especificaciones, principios, plantillas, herramientas e instrucciones del flujo. Mantener la numeración y un índice navegable.
- **RF02** Mantener el acceso a portada, guía y juego desde el servidor y los dos archivos portátiles. Conservar los récords existentes.
- **RF03** Delimitar recursos comunes, fuentes por edición, pruebas, documentos y datos locales. Solo los recursos públicos del juego se sirven al navegador.
- **RF04** Documentar las decisiones, fuentes externas, rutas de ejecución y pasos de verificación en la base y sus documentos enlazados.

### Entidades principales

Una **entrega** reúne el cambio, sus motivos y su verificación. La **configuración común** define las reglas de las dos ediciones. El **récord** pertenece al jugador de cada edición y es independiente de la configuración.

## Criterios de éxito

### Resultados medibles

- **CE01** Desde un único índice se abren la constitución y las tres especificaciones sin enlaces rotos. La próxima entrega propuesta es 003.
- **CE02** Las tres formas de jugar permiten iniciar y reintentar. Los dos accesos portátiles mantienen su ubicación y el récord de computadora conserva su valor.
- **CE03** El mapa permite ubicar los cuatro elementos de HU03 y comprobar las dos ediciones con las instrucciones publicadas.
- **CE04** Ninguna de las solicitudes de prueba a récords, código privado o especificaciones entrega su contenido.

## Supuestos y límites

Se conserva la prioridad web, el idioma, la jugabilidad, el arte y la copia original de 2024. Las pruebas usan perfiles y marcas temporales. El trabajo abarca la organización local y la documentación. La publicación y la sincronización de puntajes quedan fuera del alcance.
