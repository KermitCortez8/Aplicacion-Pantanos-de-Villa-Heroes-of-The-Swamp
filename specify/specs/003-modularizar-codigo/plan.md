# Plan de la entrega 003

La [constitución](../../.specify/memory/constitution.md) ya separa simulación, entrada, audio, dibujo y guardado. Se añade un límite cuantitativo al principio V y se incrementa su versión menor. La [investigación](research.md) explica la elección.

1. **HU01** Separar la coordinación de la partida web de los eventos, las vistas, la clasificación y el cálculo de residuos. Compartir un mapa de módulos entre navegador y pruebas. Cargar las hojas de estilo en el orden de la cascada desde las plantillas.
2. **HU01** Aislar entrada, superficies, controles y vuelo de Pygame. Mantener las transiciones en un único lugar para no duplicar reglas de pausa o reintento.
3. **HU02** Separar pruebas por área e incluir el control de tamaño en el descubrimiento de pruebas de Python.
4. **HU03** Regenerar los dos HTML. Verificar tiempos de música, atajos, clasificación y capturas. Usar perfiles y marcas temporales.

Los documentos, el material gráfico, la música y los datos se mantienen separados de los módulos ejecutables.
