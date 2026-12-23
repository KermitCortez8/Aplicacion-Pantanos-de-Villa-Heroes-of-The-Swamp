# Héroes del Pantano · GitHub Spec Kit

**Empieza por la [SPEC 000 · Base del proyecto](specs/000-base-proyecto/spec.md).** Describe lo que ve el jugador y cómo se construyen las dos ediciones. La [constitución](.specify/memory/constitution.md) establece los principios de trabajo. Cada entrega explica el motivo y la verificación de un cambio.

| Quiero consultar | Dónde está |
| --- | --- |
| Qué ve el jugador | [Portada](specs/000-base-proyecto/spec.md#portada) · [Aves](specs/000-base-proyecto/spec.md#personajes) · [Controles](specs/000-base-proyecto/spec.md#controles) |
| Cómo funciona una partida | [Estados](specs/000-base-proyecto/spec.md#estados) · [Mecánicas](specs/000-base-proyecto/spec.md#mecanicas) · [Música](specs/000-base-proyecto/spec.md#audio) · [Guardado](specs/000-base-proyecto/spec.md#datos) |
| Cómo cambiar el juego | [Tecnologías](specs/000-base-proyecto/spec.md#tecnologias) · [Arquitectura](specs/000-base-proyecto/spec.md#arquitectura) · [Parámetros](specs/000-base-proyecto/spec.md#parametros) · [Aceptación](specs/000-base-proyecto/spec.md#aceptacion) |

## Historial

| Especificación | Diseño y decisiones | Verificación |
| --- | --- | --- |
| [000 · Base vigente](specs/000-base-proyecto/spec.md) | [Plan](specs/000-base-proyecto/plan.md) | [Tareas](specs/000-base-proyecto/tasks.md) · [Lista de calidad](specs/000-base-proyecto/checklists/requirements.md) |
| [001 · Portada y audio](specs/001-portada-audio/spec.md) | [Plan](specs/001-portada-audio/plan.md) · [Fuentes](specs/001-portada-audio/research.md) | [Tareas](specs/001-portada-audio/tasks.md) · [Pruebas](specs/001-portada-audio/quickstart.md) · [Lista de calidad](specs/001-portada-audio/checklists/requirements.md) |
| [002 · Organización del proyecto](specs/002-organizar-proyecto/spec.md) | [Plan](specs/002-organizar-proyecto/plan.md) · [Fuentes](specs/002-organizar-proyecto/research.md) | [Tareas](specs/002-organizar-proyecto/tasks.md) · [Pruebas](specs/002-organizar-proyecto/quickstart.md) · [Lista de calidad](specs/002-organizar-proyecto/checklists/requirements.md) |
| [003 · Código por responsabilidad](specs/003-modularizar-codigo/spec.md) | [Plan](specs/003-modularizar-codigo/plan.md) · [Fuentes](specs/003-modularizar-codigo/research.md) | [Tareas](specs/003-modularizar-codigo/tasks.md) · [Pruebas](specs/003-modularizar-codigo/quickstart.md) · [Lista de calidad](specs/003-modularizar-codigo/checklists/requirements.md) |
| [004 · HTML en dist/](specs/004-distribuir-html/spec.md) | [Plan](specs/004-distribuir-html/plan.md) | [Tareas y comprobaciones](specs/004-distribuir-html/tasks.md) |
| [005 · Cronómetro y dificultad](specs/005-cronometro-progresion/spec.md) | [Plan](specs/005-cronometro-progresion/plan.md) · [Fuentes](specs/005-cronometro-progresion/research.md) | [Tareas](specs/005-cronometro-progresion/tasks.md) · [Pruebas](specs/005-cronometro-progresion/quickstart.md) |
| [006 · Modo de plataformas](specs/006-modo-plataformas/spec.md) | [Plan](specs/006-modo-plataformas/plan.md) · [Fuentes](specs/006-modo-plataformas/research.md) | [Tareas](specs/006-modo-plataformas/tasks.md) · [Pruebas](specs/006-modo-plataformas/quickstart.md) |
| [007 · Habilidades de las aves](specs/007-habilidades-plataformas/spec.md) | [Plan](specs/007-habilidades-plataformas/plan.md) · [Fuentes](specs/007-habilidades-plataformas/research.md) | [Tareas](specs/007-habilidades-plataformas/tasks.md) · [Pruebas](specs/007-habilidades-plataformas/quickstart.md) |
| [008 · Rutas y enemigos](specs/008-rutas-y-enemigos/spec.md) | [Plan](specs/008-rutas-y-enemigos/plan.md) · [Diseño](specs/008-rutas-y-enemigos/research.md) | [Tareas](specs/008-rutas-y-enemigos/tasks.md) · [Pruebas](specs/008-rutas-y-enemigos/quickstart.md) |
| [009 · Dash y desafío](specs/009-dash-y-desafio/spec.md) | [Plan](specs/009-dash-y-desafio/plan.md) · [Diseño](specs/009-dash-y-desafio/research.md) | [Tareas](specs/009-dash-y-desafio/tasks.md) · [Pruebas](specs/009-dash-y-desafio/quickstart.md) |
| [010 · Identidad y experiencia](specs/010-identidad-y-experiencia/spec.md) | [Plan](specs/010-identidad-y-experiencia/plan.md) · [Referencias](specs/010-identidad-y-experiencia/research.md) | [Tareas](specs/010-identidad-y-experiencia/tasks.md) · [Pruebas](specs/010-identidad-y-experiencia/quickstart.md) |
| [011 · Movimiento y amenazas](specs/011-movimiento-y-amenazas/spec.md) | [Plan](specs/011-movimiento-y-amenazas/plan.md) | [Tareas](specs/011-movimiento-y-amenazas/tasks.md) · [Pruebas](specs/011-movimiento-y-amenazas/quickstart.md) |
| [012 · Precisión de habilidades](specs/012-precision-habilidades/spec.md) | [Plan](specs/012-precision-habilidades/plan.md) | [Tareas](specs/012-precision-habilidades/tasks.md) · [Pruebas](specs/012-precision-habilidades/quickstart.md) |
| [013 · Vidas y sonido](specs/013-vidas-y-sonido/spec.md) | [Plan](specs/013-vidas-y-sonido/plan.md) | [Tareas](specs/013-vidas-y-sonido/tasks.md) · [Pruebas](specs/013-vidas-y-sonido/quickstart.md) |

## Trabajar desde la raíz del juego

El [README del juego](../README.md) explica cómo preparar el entorno. El archivo [requirements.txt](requirements.txt) de esta carpeta fija la versión de Spec Kit y se incluye en las dependencias de desarrollo. Para comprobar las entregas completas y los enlaces locales, ejecuta en PowerShell desde el directorio de `app.py`.

```powershell
.\.venv\Scripts\python.exe specify\check.py
```

Para consultar la carpeta activa y comprobar el estado de la integración, usa la [selección de raíz de GitHub Spec Kit](https://github.github.com/spec-kit/how-to/monorepo.html).

```powershell
$env:SPECIFY_INIT_DIR = (Resolve-Path .\specify).Path
.\.venv\Scripts\specify.exe integration status
.\.venv\Scripts\python.exe specify\.specify\scripts\python\check_prerequisites.py --json --paths-only
```

La selección local se guarda en `.specify/feature.json` dentro de esta carpeta. Si falta en una copia, usa `$env:SPECIFY_FEATURE_DIRECTORY = 'specs/000-base-proyecto'` antes de consultar las rutas. Elimina esa selección temporal con `Remove-Item Env:SPECIFY_FEATURE_DIRECTORY` antes de crear otra entrega. La [referencia de variables](https://github.github.com/spec-kit/env-vars.html) explica su prioridad.

## Preparar un cambio con Codex

Inicia la sesión de trabajo en `specify/` para que Codex encuentre [las habilidades](.agents/skills/) instaladas. La raíz del juego es el directorio superior. Los comandos que las habilidades indican para la raíz de Spec Kit se ejecutan aquí. Las pruebas del juego se ejecutan un nivel arriba.

1. Revisa la 000 y la constitución antes de plantear el cambio.
2. Usa `$speckit-specify` con el objetivo. Un ejemplo sería «Quiero un modo de práctica sin guardar marcas para aprender los controles».
3. Si quedan dudas, usa `$speckit-clarify`. Continúa con `$speckit-plan` y `$speckit-tasks`.
4. Revisa la coherencia con `$speckit-analyze` y ejecuta el cambio con `$speckit-implement`.
5. Prueba las ediciones afectadas. Actualiza la 000 y agrega la nueva entrega al historial. Reserva `$speckit-constitution` para cambios de principios.

[GitHub Spec Kit](https://github.github.com/spec-kit/how-to/existing-projects.html) mantiene en [`.specify/`](.specify/) la configuración, las plantillas, los scripts y la memoria. La [integración Codex](https://github.github.com/spec-kit/integrations/codex.html) usa `.agents/skills/`. Las entregas viven en [`specs/`](specs/). Estos tres nombres son relativos a `specify/` y se mantienen para que las herramientas sigan funcionando.
