# Decisiones · 005

- [MDN sobre requestAnimationFrame](https://developer.mozilla.org/en-US/docs/Web/API/Window/requestAnimationFrame) describe cómo utilizar la marca de tiempo del fotograma. El cronómetro lee el tiempo activo que ya calcula el motor. Evitar un reloj independiente permite congelar a la vez el tiempo, la dificultad y la simulación.
- [MDN sobre el rol timer](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/timer_role) explica por qué sus cambios no se anuncian continuamente. Se usa este rol junto con texto visible y el tiempo final en el diálogo.
- Los umbrales y las velocidades son decisiones de diseño ajustables. Antes se alcanzaba el ritmo máximo en 65 segundos con un intervalo de 0,43 s. La nueva curva dura 100 segundos, limita las apariciones a una cada 0,72 s y conserva el aviso incluso para objetos rápidos.
