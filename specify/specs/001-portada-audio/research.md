# Decisiones y fuentes · 15 de diciembre de 2026

## Qué es un requisito y qué es una recomendación

El alcance y la prioridad web proceden del encargo. Los documentos siguientes fundamentan las prácticas elegidas. WCAG es una recomendación técnica del W3C, PEP 8 es una guía de estilo y el resto describe APIs o métodos de trabajo. Ninguna de estas referencias implica una certificación del juego.

## Referencias del lugar

- [SERNANP, ficha del refugio](https://www.gob.pe/institucion/sernanp/informes-publicaciones/1833908-refugio-de-vida-silvestre-lospantanos-de-villa) respalda el distrito, las 263,27 hectáreas del área protegida y su papel para aves residentes y migratorias.
- [Ficha Ramsar de Los Pantanos de Villa, sitio 884](https://rsis.ramsar.org/RISapp/files/RISrep/PE884RIS_2307_es.pdf) respalda la importancia internacional del humedal. La superficie indicada en la portada corresponde al refugio según SERNANP.
- Las fotos se descargaron en tamaño de presentación de Wikimedia Commons. [Créditos y enlaces a cada original](../../../pantano/web/static/photos/creditos.json). La [licencia CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) requiere atribución y que las adaptaciones se compartan con la misma licencia. Se conservan los archivos de las vistas previas, sin retoque. El encuadre visual se ajusta con CSS. No se atribuye esa licencia a la música ni al proyecto completo.

## Decisiones técnicas

| Fuente | Aplicación concreta |
| --- | --- |
| [GitHub Spec Kit para proyectos existentes](https://github.github.com/spec-kit/how-to/existing-projects.html) y [Codex](https://github.github.com/spec-kit/integrations/codex.html) | Especificar un cambio acotado, conservar el juego y separar reglas duraderas de las tareas de esta entrega. |
| [MDN sobre módulos ES](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules) y [Jinja sobre macros e inclusiones](https://jinja.palletsprojects.com/en/stable/templates/) | Usar componentes con una responsabilidad. Compartir controles, mantener la lógica fuera de las plantillas y declarar explícitamente los módulos en el mapa de importación local y web. |
| [MDN sobre play](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/play) y [currentTime](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/currentTime) | Comenzar con una interacción de la persona, gestionar la promesa de reproducción y volver al segundo cero al reiniciar. Evitar reproducir otra instancia al continuar. |
| [Page Visibility API](https://developer.mozilla.org/en-US/docs/Web/API/Page_Visibility_API) y [música de Pygame CE](https://pyga.me/docs/ref/music.html) | Detener el reloj y pausar la pista al salir. Diferenciar `pause/unpause` de `stop/play`. |
| [WCAG 2.2](https://www.w3.org/TR/WCAG22/), [imágenes informativas](https://www.w3.org/WAI/tutorials/images/informative/) y [patrón de carrusel](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/) | Texto alternativo (1.1.1), reflujo (1.4.10), teclado (2.1.1), foco visible (2.4.7), controles con nombre (4.1.2). La galería es manual y anuncia la foto activa. |
| [PEP 8](https://peps.python.org/pep-0008/) y [pruebas en Flask](https://flask.palletsprojects.com/en/stable/testing/) | Mantener funciones acotadas y probar rutas con el cliente de Flask sin iniciar un servidor público. |
| [Diátaxis](https://diataxis.fr/) | Separar inicio rápido, referencia de configuración, decisiones de diseño y receta de verificación. |

## Alternativas

Una biblioteca de interfaz o un servicio remoto para la galería añadirían dependencias al archivo portátil. Los controles HTML y los módulos ya disponibles cubren el alcance. Se mantienen los puntajes locales y la banda sonora del proyecto original. Antes de una publicación externa conviene verificar la procedencia de esa pista.
