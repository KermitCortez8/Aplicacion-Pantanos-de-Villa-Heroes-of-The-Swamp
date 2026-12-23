# SPEC 010 · El humedal y la elección de partida

**Fecha** 16 de diciembre de 2026 · **Base** [SPEC 000](../000-base-proyecto/spec.md)

## Objetivo

Quien llega por primera vez debe reconocer el lugar, comparar los dos modos y saber qué botón usar con su ave. Quien vuelve debe poder empezar desde la portada en dos acciones, con las preferencias guardadas.

## Historias de usuario

1. **P1 · Entrar al juego.** Puedo pulsar Jugar ahora en la portada sin escuchar música ni esperar un tutorial. El selector queda listo para elegir o jugar.
2. **P1 · Elegir con información.** Puedo comparar Vuelo y Plataformas a partir de una escena por modo. Si elijo Plataformas desde la explicación, el selector respeta esa decisión.
3. **P1 · Entender mi ave.** Al cambiar de ave veo la selección y una indicación de movimiento. En un teléfono reconozco los nombres de los botones. En computadora encuentro las teclas.
4. **P2 · Conocer el refugio.** Puedo distinguir las imágenes del juego de las fotografías acreditadas y consultar las fuentes del refugio.

## Criterios de aceptación

- La portada ofrece una llamada principal, navegación por teclado y menú compacto. Los adornos respetan la preferencia web de movimiento reducido.
- El selector mantiene accesibles el modo, el ave, Jugar y la ayuda en pantallas pequeñas. La vista ampliada puede ocultarse si falta altura.
- Los menús web y de escritorio usan la misma jerarquía. Los cuadros de pausa mantienen el contexto de la partida.
- Siguen disponibles los tres recorridos, el vuelo, los controles de cada ave, las marcas separadas y el reinicio de audio al reintentar.
- Los HTML portátiles conservan la navegación y los recursos visuales sin red.

## Alcance

Se conservan los personajes, la física, el balance, el contenido educativo y los datos locales. Las capturas ilustran la interfaz. La [verificación](quickstart.md) describe cómo repetir las pruebas.
