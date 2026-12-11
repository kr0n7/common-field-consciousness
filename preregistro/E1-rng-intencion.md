# Preregistro OSF: E1 RNG + intención

Basado en [plantilla-osf.md](plantilla-osf.md) y en el protocolo de [docs/05-experimentos.md](../docs/05-experimentos.md). Campos prefijados desde el protocolo; lo marcado **POR FIJAR** se decide antes de registrar.

- **Estado:** borrador (diseño casero). Sustituido por la [enmienda 1](E1-enmienda1-gcp.md): análisis confirmatorio sobre datos públicos del GCP.

## Hipótesis
- H1: la intención dirigida desplaza la media de un generador aleatorio físico (alta > baja).

## Diseño
- Bloques de 1 min; orden alta / baja / sin intención asignado por máquina y revelado al empezar cada bloque.
- Control: ejecuciones sin nadie presente, mismo horario.
- Fuente: TRNG por hardware; RNG del SO como control.

## Muestreo
- N en bits: ~6,2 M bits por condición (50,05 % vs 50 %, α=0,05 unilateral, potencia 0,8).
- Regla de parada: al alcanzar N en bits. **POR FIJAR:** número de sesiones y calendario.

## Análisis
- Primario: z acumulado de la diferencia alta-baja (una sola prueba).
- Bayes factor con prior estrecho centrado en 0. **POR FIJAR:** escala del prior.
- Efecto mínimo detectable declarado: ~0,0006 en proporción.
- Prohibido elegir ventanas o eventos a posteriori.

## Publicación
- Bits crudos con sello temporal, script y hash del preregistro.
