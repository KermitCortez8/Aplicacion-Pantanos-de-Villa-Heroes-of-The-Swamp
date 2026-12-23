# Verificación · 005

Con el [entorno del juego](../../../README.md) preparado, ejecutar desde la raíz.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
npm test
.\.venv\Scripts\python.exe app.py --exportar
.\.venv\Scripts\python.exe -m tests.browser_flow
.\.venv\Scripts\python.exe specify/check.py
```

## Qué observar

1. Mantener el cronómetro en 00:00.00 durante la preparación. Pausar en vuelo y confirmar que el diálogo muestra exactamente el valor detenido. Continuar y comprobar que la espera previa al vuelo no suma centésimas.
2. Terminar un intento y guardar un nombre. Comparar el tiempo final con la fila de clasificación. Reintentar y observar nivel 1, marcador a cero y música desde el comienzo.
3. Abrir la ayuda para reconocer los cinco residuos. Tras cada umbral, el primer turno disponible introduce el tipo nuevo. La botella entra desde 15 s, la lata desde 35 s y el bidón desde 60 s.
4. Comparar la [vista de referencia del nivel 3](../../../docs/vuelo.png) con el juego en navegador. La posición del ave y los residuos varía en cada vuelo.

## Cobertura

Las pruebas [JavaScript](../../../tests/web/progression.js) y [Python](../../../tests/test_progression.py) comprueban el minuto, las centésimas, los umbrales, el intervalo máximo de dificultad y el tope simultáneo. La [prueba de pausa](../../../tests/browser_clock.py) usa Chromium con servidor y sin conexión. El escritorio se comprueba con superficies y dispositivos virtuales.

Para observar la progresión completa se hicieron tres simulaciones de 125 segundos continuando después de los impactos solo en la prueba. En las tres aparecieron los cinco tipos y hubo como máximo siete residuos. La captura del navegador se obtuvo durante una partida con entradas de teclado y azar reproducible. La valoración de dificultad sigue siendo una decisión de diseño pendiente de experiencia de jugadores.
