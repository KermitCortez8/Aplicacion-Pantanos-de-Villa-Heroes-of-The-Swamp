# Tareas · 004

- [x] HU01 Trasladar las páginas a `dist/` y comprobar la navegación mediante `tests/browser_flow.py`.
- [x] HU02 Actualizar el exportador, la ayuda del comando y las pruebas de tamaño.
- [x] HU02 Actualizar el README, la constitución y la 000. Verificar enlaces y regeneración.
 
## Resultado

Los dos HTML se regeneraron en `dist/` con las mismas huellas SHA-256 que tenían en la raíz. Las 21 pruebas de Python y el recorrido de Chromium con servidor y sin conexión finalizaron correctamente. Una marca temporal de 123 segundos siguió visible al cambiar la ruta del juego en un perfil aislado de Chromium. Otros navegadores pueden tratar de forma diferente los archivos locales.
