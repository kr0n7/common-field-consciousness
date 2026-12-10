# E4 · Condición humana (diseñada, no ejecutada)

## Objetivo
Medir la coincidencia por par entre humanos en la misma batería que los modelos (`tasks.py`), con y sin objetivo de coordinación. Es la referencia de H2 (copias idénticas > modelos distintos > humanos) y la base para "modelo → humano".

## Diseño
- Entre sujetos: cada participante cae al azar en **solo** (`HUMAN_SOLO`) o **coord** (`HUMAN_COORD`, ver `prompts.py`) y responde los 12 ítems en orden aleatorio.
- Formulario anónimo (Google Forms, Tally o similar). Sin nombre, correo, IP ni datos demográficos identificables. Solo: idioma de respuesta y franja de edad (18-29, 30-49, 50+), opcionales.
- Traducción al español de los 12 ítems, fijada antes de recoger datos; la versión inglesa se usa con hablantes de inglés. Se analizan por separado y juntos.
- Ítems `nycplace` y `nyctime`: se mantienen por comparabilidad con Schelling (1960) y Mehta, Starmer y Sugden (1994, AER 84:658-673). Se añade una variante local si el grupo no conoce Nueva York (no entra en el análisis primario).

## Muestra
- N = 120 (60 solo, 60 coord). Simulación (distribución con P_same≈0,23): SE de P_same por ítem ≈0,034 con n=60 (≈0,041 con n=40); media de 12 ítems ≈0,010. Diferencia detectable entre brazos ≈0,04 (potencia 0,8, α=0,05), suponiendo ítems independientes. Recalcular con un piloto de 10.
- Exclusión preregistrada: respuestas no normalizables en >3 ítems.

## Datos
- CSV en `results/E4/human/` con columnas `participante,item,cond,respuesta` (`participante` = número secuencial, `cond` ∈ {solo, coord}).
- `analyze.py` los lee automáticamente y calcula: P_same humano coord, P_same humano solo, y P_cross modelo(`coord_human`) × humano(coord).

## Consentimiento
Texto breve al inicio: juego de coordinación anónimo, uso científico abierto (CC-BY-4.0), sin datos identificables, abandono libre.
