# Plan técnico · 002

**Alcance** [SPEC 002](spec.md) · [Fuentes y decisiones](research.md) · [Constitución](../../.specify/memory/constitution.md)

| Historia | Cambio previsto | Comprobación |
| --- | --- | --- |
| HU01 | Trasladar el espacio de GitHub Spec Kit completo a `specify/`, regenerar la integración instalada y actualizar el índice. | Resolver plantillas, revisar los manifiestos, comprobar 000–002 y simular 003 sin crear archivos. |
| HU02 | Conservar las URL y los dos HTML. Mover el récord a `data/`, crear el directorio al guardar y ofrecer `app.py --escritorio`. | Comparar las huellas SHA-256 antes y después, ejecutar Chromium con y sin red, probar el ciclo nativo y fallos de escritura. |
| HU03 | Separar `pantano/web/`, `pantano/desktop/` y `pantano/assets/`. Mantener la composición común para Flask y la exportación. | Probar dos instancias de Flask, acceso a recursos, aislamiento y coincidencia de reglas. Verificar los enlaces de la 000 y del README. |

## Revisión de principios

La web sigue siendo la entrada principal. Se conservan las fotos, la información del refugio, los controles y el ciclo musical. Las dos simulaciones leen la misma configuración. El archivo original de 2024 queda fuera de la migración. Las decisiones mantienen los cinco principios de la constitución. Solo cambian las rutas que esta menciona.

## Orden de migración

1. Verificar los directorios y guardar las huellas de los archivos de usuario y de las páginas.
2. Trasladar el espacio de especificaciones y verificar la integración.
3. Agrupar fuentes y recursos. Cambiar los puntos de entrada, la persistencia y las pruebas en conjunto.
4. Regenerar, comparar y recorrer ambas páginas. Actualizar la referencia base y comprobar los enlaces.
