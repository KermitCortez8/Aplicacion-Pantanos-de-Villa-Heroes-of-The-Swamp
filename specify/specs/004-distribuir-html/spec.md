# SPEC 004 · Distribución de los HTML portátiles

**Fecha** 15 de diciembre de 2026 · [Base del proyecto](../000-base-proyecto/spec.md)

## Historias y aceptación

- **HU01 · P1** Como jugador quiero abrir la portada y el juego en una misma carpeta sin servidor. Al abrir `dist/Inicio.html` puedo ir al selector, consultar la guía y volver a la portada sin conexión.
- **HU02 · P1** Como responsable del proyecto quiero distinguir las fuentes de las salidas. Al exportar, se crea `dist/` si falta y se actualizan los dos HTML sin escribir copias en la raíz.

## Requisitos y límites

La distribución conserva los enlaces relativos. La excepción de 100 líneas para páginas portátiles se limita a los dos archivos generados en `dist/`. Las plantillas y cualquier otro código propio siguen sujetos al límite. Las rutas del servidor y la edición de escritorio se mantienen.

La ubicación en `dist/` sustituye la decisión de conservar los dos archivos en la raíz tomada en la entrega 002. Los puntajes de archivos locales dependen del navegador y del perfil.
