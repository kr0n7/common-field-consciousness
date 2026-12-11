# Preregistro OSF: E3 Sincronía cerebral entre dos personas

Basado en [plantilla-osf.md](plantilla-osf.md) y en el protocolo de [docs/05-experimentos.md](../docs/05-experimentos.md). Campos prefijados desde el protocolo; lo marcado **POR FIJAR** se decide antes de registrar.

- **Estado:** borrador

## Hipótesis
- H1 (débil): sincronía (a) interacción > pares falsos.
- H2: (a) > (b) tras quitar lo predicho por el estímulo compartido.
- H3 (fuerte): (d) separación + intención > (c) separación sin estímulo.

## Diseño
- Condiciones (a)-(d) con orden aleatorizado por máquina; instrucciones iguales en (c) y (d).
- Prueba previa de desfase entre relojes con evento común.
- Hardware según salida de E3.0.

## Muestreo
- N de sesiones calculado con el efecto de E3.0-A. **POR FIJAR.**

## Variables y análisis
- Métrica primaria: AEC en una banda fijada (**POR FIJAR** banda), épocas ≥3 s.
- Nulos: pseudo-parejas, desplazamiento temporal, condición (c).
- Covariables: acelerómetro y PPG; excluir ventanas con habla en el primario.
- Exploratorio: embeddings UBM (200 Hz, 0,1-75 Hz, notch 50 Hz, ventanas 8 s).

## Controles exógenos (E11, añadido 2026-12-10)
- Covariables: Kp horario (GFZ), amplitud 50 Hz por registro, hora local, temperatura.
- Nulo extra: pseudo-pares desplazados ±24 h y ±7 días.

## Controles exógenos (E11, H12)
- Covariables: índice Kp (GFZ Potsdam, horario), amplitud de 50 Hz en cada registro, hora local, temperatura.
- Nulo extra: pseudo-pares desplazados ±24 h y ±7 días. Solo cuenta el exceso simultáneo que sobrevive a las covariables.
