# Prueba de Plataformas

1. Abrir `dist/Jugar.html` o ejecutar `python app.py --escritorio`. Elegir Plataformas.
2. Avanzar con D o la flecha derecha y saltar con Espacio. En pantalla táctil mantener la dirección y pulsar Saltar. Verificar que la cámara sigue al ave y que el marcador blanco se desplaza.
3. Tras las dos primeras plumas, caminar hacia el [manchón](../../../docs/aceite.png). Comprobar el regreso al último islote, la conservación de las plumas y el aro de protección temporal. Saltar por encima para continuar.
4. Pasar una pluma de largo y seguir la flecha de regreso. Alcanzar la bandera con 6 plumas, después con 8 y por último con 10.
5. Pausar ante un enemigo y comprobar que el tiempo, el enemigo y el escudo quedan congelados. Reintentar y comprobar los contadores.
6. Verificar que el resultado se conserva al volver a abrir el juego y que Vuelo mantiene su propia marca.

## Comandos desde la raíz del juego

```powershell
python -m unittest discover -s tests
node --test tests/game.test.js
python app.py --exportar
python -m tests.browser_flow
python specify/check.py
```

El escenario de navegador recorre la web servida y el archivo local sin red. El modo táctil se verifica mediante emulación de Chromium.
