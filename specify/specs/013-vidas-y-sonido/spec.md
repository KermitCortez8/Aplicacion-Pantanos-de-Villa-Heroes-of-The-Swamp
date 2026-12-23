# 013 · Corazones, sonido y fin de partida en Plataformas

**Fecha** 23 de diciembre de 2026 · **Base** [000](../000-base-proyecto/spec.md)

## Historias y criterios de aceptación

1. **P1 · Medir el riesgo.** Al iniciar la ruta veo tres corazones junto al tiempo en la web y en la esquina superior izquierda en escritorio. Al cruzar una bandera mantengo las vidas que me quedan.
2. **P1 · Recuperarme de un error.** Cada impacto con aceite, bolsa, botella o chorro y cada caída al agua vacían un corazón. Si sobrevivo, reaparezco en el último apoyo estable con mis plumas, el reloj en marcha y 1,25 segundos de protección frente a impactos.
3. **P1 · [Entender la derrota](../../../docs/fin-de-partida.png).** Al perder el último corazón se detienen el reloj y la música. Veo un corazón roto, «Fin de partida», el tiempo, el nombre del nivel y sus plumas recogidas. Puedo reintentar o ir al menú. El intento queda fuera de los récords y la clasificación.
4. **P2 · Reconocer eventos por el sonido.** Un golpe, una caída, una meta y una derrota tienen señales propias. El control de sonido abarca todos los efectos y la música.

## Reglas y casos límite

- El mismo paso de simulación solo descuenta una vida aunque coincidan varios peligros. El aro evita golpes consecutivos. Otra caída cuenta incluso con el aro activo.
- La red atrapa y la nube ralentiza. Ninguna quita vidas por contacto.
- Una derrota termina la simulación sin otra reaparición. Reintentar limpia los efectos, reinicia la música, las tres vidas y las plumas desde La orilla. Conserva el ave y la preferencia de sonido.
- Una victoria con un corazón restante sigue siendo válida. Vuelo mantiene su regla del primer choque.
- El mismo comportamiento se ofrece en Flask, en el HTML portátil y en Pygame. El juego sigue funcionando aunque falte el dispositivo de sonido.

[Plan](plan.md) · [Tareas](tasks.md) · [Verificación](quickstart.md)
