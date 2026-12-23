# Plan técnico

- [Reglas](../../../pantano/assets/juego.json) comparte ubicaciones, tiempos, ralentización y los índices de las plumas del jefe. Los índices de islotes empiezan en cero.
- [Amenazas web](../../../pantano/web/static/js/threats.js) y [amenazas de escritorio](../../../pantano/desktop/threats.py) aplican contactos en pasos de hasta 1/120 s. La resolución de plumas y bandera se separa en los dos módulos de recogida.
- [Jefe web](../../../pantano/web/static/js/boss.js) y [jefe de escritorio](../../../pantano/desktop/boss.py) derivan las cargas de las plumas pendientes. Cada fase reinicia el aviso. El período de emisión pasa de 3,1 a 2,65 y 2,2 segundos. Cruzar un chorro activo aplica el mismo retorno que tocar aceite.
- [Canvas](../../../pantano/web/static/js/particles.js) y [Pygame](../../../pantano/desktop/particles.py) dibujan eventos fechados por el reloj del intento. La cola guarda como máximo 16 eventos. La decoración y el rebote visual no alteran las colisiones.
- [Web Audio](../../../pantano/web/static/js/sounds.js) y [Pygame Mixer](../../../pantano/desktop/sounds.py) reproducen los tres WAV locales y respetan el silencio. El MP3 mantiene su ciclo por intento.
- La clasificación usa `platforms.tide.` en el navegador y `data/plataformas-marea.txt` en escritorio. Las partidas previas no se modifican.

La entrega reúne los cambios de movimiento y enemigos que comparten el reloj, los avisos y las pruebas de recorrido.
