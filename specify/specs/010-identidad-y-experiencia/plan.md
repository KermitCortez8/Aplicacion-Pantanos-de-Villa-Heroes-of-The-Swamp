# Plan de implementación

1. Conservar Flask, Jinja, Canvas y Pygame CE. Usar los recursos locales y dibujar el emblema del humedal en SVG. Distribuir los mismos componentes desde Flask y la exportación.
2. Componer en [la portada](../../../pantano/web/templates/landing.html) la ilustración, [las escenas de cada modo](../../../pantano/web/templates/components/how.html) y la galería acreditada. Usar el fragmento `#plataformas` para la entrada directa.
3. Separar los estilos del [selector](../../../pantano/web/static/css/game/picker.css) de la adaptación por tamaño. Actualizar el retrato desde la selección de ave y el consejo desde [los modos](../../../pantano/web/static/js/modes.js).
4. En [Pygame](../../../pantano/desktop/menu.py), registrar las zonas pulsables en coordenadas lógicas y preparar las imágenes grandes al cargar el atlas. Mantener estados, audio y datos en sus módulos actuales.
5. Comprobar las dos distribuciones web en Chromium, la ventana lógica de escritorio y el límite de 100 líneas físicas por archivo fuente. Regenerar capturas y HTML.

El cambio no exige dependencias, fuentes remotas, migraciones de datos ni servicios de terceros.
