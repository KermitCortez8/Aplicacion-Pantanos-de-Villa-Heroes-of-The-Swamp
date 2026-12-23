# Decisiones de arquitectura · 002

Revisión del 15 de diciembre de 2026. Las fuentes describen los mecanismos disponibles. La estructura concreta responde a las dos ediciones de Héroes del Pantano.

## Dónde vive Spec Kit

[GitHub documenta las raíces anidadas](https://github.github.com/spec-kit/how-to/monorepo.html) y distingue la [selección del proyecto y de la entrega](https://github.github.com/spec-kit/env-vars.html). La [integración Codex](https://github.github.com/spec-kit/integrations/codex.html) instala habilidades en `.agents/skills/`. Se eligió `specify/` como raíz de trabajo del kit. Dentro conserva los nombres oficiales `.specify/`, `.agents/skills/` y `specs/`. Así se mantienen la resolución de plantillas, los manifiestos y la numeración sin copias ni enlaces dependientes de Windows.

El coste es que las habilidades se descubren al trabajar desde esa subcarpeta. Desde la raíz del juego se pueden invocar directamente los scripts y seleccionar el proyecto con `SPECIFY_INIT_DIR`. La [guía del kit](../../README.md) explica ambos casos.

## Cómo se ejecuta el juego

La [guía de empaquetado de Python](https://packaging.python.org/en/latest/discussions/src-layout-vs-flat-layout/) explica que la disposición con `src/` normalmente necesita instalar el propio paquete para ejecutarlo. Se eligió un paquete importable `pantano/` junto a `app.py` para mantener el arranque directo después de instalar las dependencias. La [estructura de referencia de Flask](https://flask.palletsprojects.com/en/stable/tutorial/layout/) reúne la aplicación, sus plantillas y estáticos, y separa las pruebas.

Las [fábricas de Flask](https://flask.palletsprojects.com/en/stable/patterns/appfactories/) permiten crear aplicaciones independientes durante las pruebas. Un [Blueprint](https://flask.palletsprojects.com/en/stable/blueprints/) agrupa las tres páginas y la entrega de recursos. Las mismas funciones de composición reciben enlaces del servidor o enlaces portátiles. Esto evita mantener una segunda versión de la portada.

## Recursos públicos y datos privados

Flask recomienda [send_from_directory](https://flask.palletsprojects.com/en/stable/api/#flask.send_from_directory) para servir solicitudes del cliente desde directorios predeterminados. Se separan `pantano/assets/` y `pantano/web/static/` del código, las especificaciones y `data/record.txt`. El modelo de vuelo importa la configuración común y funciona sin inicializar una ventana. La interfaz se ocupa de dispositivos, eventos y dibujo.

[MDN explica los límites de localStorage](https://developer.mozilla.org/en-US/docs/Web/API/Window/localStorage) cuando la página se abre con `file:`. Se conservan la ubicación de los dos HTML y las claves de guardado para evitar cambiar de dirección. Cada navegador decide cómo persiste los datos de archivos locales. Las pruebas usan perfiles aislados.
