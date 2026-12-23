# 006 · Modo de plataformas

**Fecha** 15 de diciembre de 2026 · **Prioridad** Web, con paridad en escritorio

## Historias y aceptación

1. **P1 · Elegir un reto.** Desde el menú puedo escoger Vuelo o Plataformas con cualquiera de las tres aves. Vuelo sigue seleccionado al abrir. La ayuda y el récord corresponden al modo elegido.
2. **P1 · Cruzar el humedal.** Me desplazo a ambos lados y salto entre islotes. Reúno tres plumas por recorrido y alcanzo la bandera. Si faltan plumas puedo retroceder. Una caída devuelve el ave al último apoyo y conserva el progreso. La dificultad crece con los islotes móviles y más estrechos.
3. **P1 · Terminar y repetir.** Al completar los tres recorridos veo el tiempo total de juego activo. En Plataformas gana el menor tiempo. La pausa conserva el estado y el reintento restablece nivel, reloj, plumas y música.
4. **P2 · Jugar en móvil.** Puedo mantener un botón de dirección y saltar a la vez. Girar la pantalla conserva la posición y el nivel.

## Criterios de éxito

- CE01. Los tres niveles son superables con las mismas reglas en navegador y escritorio.
- CE02. No hay saltos infinitos, recogidas duplicadas ni victorias sin todas las plumas.
- CE03. Cambiar de modo conserva el récord de vuelo y separa las clasificaciones. Abandonar no guarda tiempos.
- CE04. La página portátil funciona sin red, con los mismos recursos y controles que Flask.
