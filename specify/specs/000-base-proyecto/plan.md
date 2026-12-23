# 000 · Plan de verificación de la base

**Objeto** Contrastar la [SPEC 000](spec.md) con el proyecto que ya existe. La arquitectura y sus decisiones se mantienen en [la propia especificación](spec.md#arquitectura). Este plan describe cómo comprobarla al actualizarla.

## Cobertura

| Comprobación | Evidencia que se debe contrastar | Criterios |
| --- | --- | --- |
| Portada y menú | Plantillas, archivos exportados, tres créditos y recorrido en navegador. | CE01, CE02, CE07 |
| Partida | Selección predeterminada, tiempo activo, aviso, choque y reinicio en ambos motores. | CE02, CE03, CE04 |
| Pista | Reproducción en navegador, eventos de pausa y reintento, llamadas al mezclador de escritorio. | CE04, CE05 |
| Datos | Orden de cinco marcas, empate, borrado de la lista, récord de escritorio y almacenamiento no disponible. | CE06, CE08 |
| Compatibilidad | Archivos portátiles con red desactivada, servidor local y ejecución independiente de escritorio. | CE08 |

## Procedimiento reproducible

La suite de Python incluye la [regla de 100 líneas](../../../tests/test_code_size.py). Revisar también las responsabilidades de cada módulo según la [arquitectura](spec.md#arquitectura).

Con el [entorno de desarrollo](../../../README.md) instalado, ejecutar desde la raíz del proyecto.

```powershell
node --test tests/game.test.js
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m tests.browser_flow
.\.venv\Scripts\python.exe specify\check.py
```

Si cambian fuentes de la web, regenerar los HTML antes de probarlos con `.\.venv\Scripts\python.exe app.py --exportar`. Si solo se revisa documentación, usar los archivos existentes.

## Límites y revisión

La [constitución](../../.specify/memory/constitution.md) exige una experiencia web prioritaria, escritorio compatible, partidas predecibles y componentes separados. Comprobar los parámetros y las diferencias de edición contra las secciones 5–7 antes de cerrar una actualización. Registrar en una entrega numerada cualquier cambio funcional.

Las pruebas automáticas cubren parte de los criterios. El recorrido utiliza Chromium con toque simulado. Las pruebas nativas emplean dispositivos virtuales y un doble del mezclador. Para validar la experiencia en hardware real hay que comprobar aparte la escucha, el tacto, la legibilidad y el foco.
