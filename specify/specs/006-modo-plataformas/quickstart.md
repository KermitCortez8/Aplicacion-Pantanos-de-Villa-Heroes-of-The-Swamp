# Verificación de Plataformas

1. Desde la raíz, abrir `dist/Jugar.html`, iniciar `python app.py` o usar `python app.py --escritorio`.
2. Seleccionar **Plataformas**, consultar **Cómo jugar** y elegir un ave. Verificar que el récord cambia con el modo.
3. Mantener la derecha y pulsar Espacio. Soltar la dirección sobre el siguiente islote. En móvil mantener ▶ y tocar Saltar con otro dedo. Comprobar el indicador de plumas y el cronómetro.
4. Caminar fuera de un islote. Confirmar que el ave reaparece en el último apoyo y conserva las plumas. Pausar y comprobar que el tiempo no avanza.
5. Alcanzar una bandera sin todas las plumas. Volver por las que faltan y regresar a la meta. Terminar La orilla, El totoral y El mirador.
6. Guardar el resultado en la web, reintentar y comprobar el reinicio de la música, del reloj y de las plumas. Regresar al menú y verificar que el récord de Vuelo sigue igual.

## Verificación automática desde la raíz

```powershell
python -m unittest discover -s tests
node --test tests/game.test.js
python app.py --exportar
python -m tests.browser_flow
python specify/check.py
```

El escenario de Chromium usa la página servida y el archivo local sin conexión. El recorrido de teclado controla el avance de los fotogramas sin alterar las posiciones ni las reglas.
