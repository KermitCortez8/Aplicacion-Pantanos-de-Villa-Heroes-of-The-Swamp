# Revisión de calidad · SPEC 000

**Propósito** Comprobar que la [especificación base](../spec.md) cubre el producto y distingue las reglas comunes de las particularidades de cada edición.

**Fecha** 15 de diciembre de 2026. Las marcas registran la revisión documental. El [plan de verificación](../plan.md) identifica las comprobaciones del juego.

## Calidad del contenido

- [x] CHK001 Las historias explican qué quiere conseguir la persona y por qué.
- [x] CHK002 Los recorridos y controles se entienden sin leer el código.
- [x] CHK003 La portada, las tres aves y el modo de supervivencia se describen desde la experiencia del jugador.
- [x] CHK004 Se cubren escenarios, requisitos, entidades, criterios, supuestos y límites.

## Requisitos completos

- [x] CHK005 No quedan marcadores de plantilla ni preguntas abiertas sobre el alcance actual.
- [x] CHK006 Cada requisito RF01–RF09 tiene al menos un criterio observable.
- [x] CHK007 Los ejemplos permiten verificar tiempos, choques, empates y reintentos.
- [x] CHK008 Los criterios CE01–CE08 se pueden comprobar sin conocer la implementación.
- [x] CHK009 Las cinco historias tienen un recorrido de prueba independiente.
- [x] CHK010 Se contempla perder el foco, girar la pantalla y jugar sin audio, persistencia o red.
- [x] CHK011 Se separan las funciones disponibles de las ampliaciones futuras.
- [x] CHK012 Se identifican dependencias, recursos, datos y límites de compatibilidad.

## Aptitud como referencia

- [x] CHK013 El contrato funcional y la referencia técnica tienen secciones diferenciadas dentro de la 000.
- [x] CHK014 Se distinguen la web servida, su exportación portátil y la aplicación de computadora.
- [x] CHK015 Se contrastaron las reglas configurables con los dos motores y se explicaron sus diferencias.
- [x] CHK016 Los índices enlazan a la base y se conserva el historial de las entregas 001 y 002.

## Decisión de alcance

La plantilla genérica de Spec Kit recomienda separar los detalles de implementación. El encargo de la 000 pide incluir tecnologías y arquitectura en la misma especificación. Las secciones 1–4 definen el producto y las secciones 5–9 documentan las decisiones técnicas y su mantenimiento.
