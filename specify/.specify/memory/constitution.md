# Constitución de Héroes del Pantano

**Versión 1.1.1 · Adopción y última revisión 2026-12-15**

## Principios del producto

### I. El humedal es el punto de partida
Creamos un videojuego de vuelo en español inspirado en los Pantanos de Villa, Chorrillos, Lima. La persona elige un ave, evita residuos y trata de superar su tiempo. El objetivo educativo es relacionar ese reto con el cuidado de un humedal real. Distinguir las mecánicas ficticias de los datos de campo. Enlazar fuentes primarias para ubicación, protección y biodiversidad. Documentar procedencia, autoría, licencia y cambios de cada fotografía. Reservar la ilustración para representar el juego.

### II. Navegador primero, escritorio compatible
Mantener dos ediciones. La web ofrece una portada educativa y acceso directo al juego con teclado, ratón y pantalla táctil. Pygame permite jugar en computadora sin servidor. El HTML portátil pertenece a la web. Mantener las reglas de movimiento, obstáculos y puntuación en `pantano/assets/juego.json` cuando sean comunes. Documentar las diferencias de plataforma. Preservar partidas, rutas y récords existentes siempre que se cambie la presentación.

### III. Partidas predecibles
Una partida nueva reinicia tiempo, obstáculos, posición y pista. La preparación y la pausa no suman puntos. Al perder el foco o esconder la pestaña se pausa la experiencia y se requiere una acción explícita para continuar. Conservar la posición musical durante una pausa, respetar el silencio y permitir jugar aunque falle el audio. Tratar la falta de almacenamiento como una limitación de persistencia.

### IV. Interfaz comprensible y accesible
Usar español, controles HTML nativos y nombres claros. Mantener foco visible, estructura de encabezados, navegación por teclado, texto alternativo para fotos y reducción de movimiento opcional. No comunicar un peligro solo por color o sonido. Evitar carruseles automáticos. Evaluar la interfaz contra los criterios aplicables de [WCAG 2.2](https://www.w3.org/TR/WCAG22/) y registrar qué se ha comprobado. La meta de diseño es AA, sin declarar conformidad sin auditoría.

### V. Límites de componentes y pruebas
Separar simulación, dibujo, entrada, persistencia y audio. Mantener el motor independiente del DOM o de una ventana. Una plantilla compone la página, un componente con nombre resuelve una responsabilidad y las macros se reservan para elementos repetibles. Usar [módulos ES](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules), [Jinja](https://jinja.palletsprojects.com/en/stable/templates/) y [PEP 8](https://peps.python.org/pep-0008/). Evitar duplicar reglas y editar a mano archivos exportados. Probar cada cambio de comportamiento y cubrir al menos un caso de fallo.

#### Tamaño y responsabilidad de los archivos

El máximo es **100 líneas físicas por archivo** para Python, JavaScript, CSS y plantillas HTML o Jinja del proyecto, incluidas las pruebas y las herramientas propias. Se cuentan comentarios y líneas vacías. El límite es inclusivo. Al superarlo, extraer una responsabilidad identificable y darle un nombre que explique su función. Evitar comprimir instrucciones o dividir archivos por número de línea.

La [prueba de tamaño](../../../tests/test_code_size.py) revisa también archivos nuevos. Se excluyen `dist/Inicio.html` y `dist/Jugar.html`, la copia histórica, las dependencias, las cachés y el contenido administrado por Spec Kit. Al adoptar otro lenguaje, incorporar sus extensiones al control. La [entrega 003](../../specs/003-modularizar-codigo/spec.md) registra la motivación y el alcance.

## Flujo de cambio y gobierno

La raíz de GitHub Spec Kit es [specify/](../../README.md). Las rutas que siguen parten de la raíz del juego. La [SPEC 000](../../specs/000-base-proyecto/spec.md) mantiene la descripción vigente y la arquitectura. Actualizarla al integrar una entrega.

1. Escribir en `specify/specs/NNN-nombre/spec.md` el beneficio, las historias priorizadas, los límites y criterios medibles antes de diseñar la solución.
2. En `plan.md` contrastar la propuesta con estos principios. En `research.md` justificar las decisiones con documentación primaria. Distinguir las recomendaciones externas de las decisiones propias.
3. Dividir `tasks.md` por historia y archivo. Implementar y verificar el resultado, dejando instrucciones reproducibles, pruebas y limitaciones. Actualizar el README y regenerar las salidas afectadas antes de cerrar.
4. Si una decisión contradice un principio, registrar motivo, alternativas y efectos en el plan. Para modificar esta constitución, documentar el cambio y su impacto. Incrementar la versión mayor si se elimina un compromiso, la menor al incorporar uno nuevo y el parche para aclaraciones.

Aplicamos [GitHub Spec Kit](https://github.github.com/spec-kit/how-to/existing-projects.html) a los cambios del producto. El proyecto puede desarrollarse sin cuenta, repositorio remoto ni publicación. Las referencias son criterios técnicos y editoriales, no una certificación.
