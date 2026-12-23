# Verificación de las habilidades

1. Abrir `dist/Jugar.html` o ejecutar `python app.py --escritorio`. Elegir Plataformas y comprobar los tres nombres de habilidad.
2. Con el pato, saltar con Espacio y pulsar X. La estela debe seguir la dirección inicial aunque se pulse el sentido contrario. Al caer, activar el dash para detener brevemente el descenso. Esperar a aterrizar y comprobar que la carga vuelve al terminar el enfriamiento.
3. Con la garza, saltar y pulsar Mayús en el aire. Comprobar que gana altura una sola vez. Con el pelícano, activar la habilidad en la bajada y verificar que la caída se ralentiza temporalmente.
4. En pantalla táctil probar el botón de cada ave y comprobar que las flechas se mantienen pulsadas independientemente. Probar pausa, reintento y vuelta a Vuelo.
5. Desde la raíz ejecutar `python -m unittest discover -s tests`, `node --test tests/game.test.js`, `python app.py --exportar`, `python -m tests.browser_flow` y `python specify/check.py`.

Las pruebas cubren los dos motores, la web servida y el archivo local sin red. Las verificaciones táctiles de desarrollo se hacen con la emulación de Chromium.
