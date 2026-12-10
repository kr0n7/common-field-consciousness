# Preregistro OSF: E8 CHSH entre mentes separadas (H8)

Basado en [plantilla-osf.md](plantilla-osf.md) y en el protocolo de [docs/05-experimentos.md](../docs/05-experimentos.md). Campos prefijados desde el protocolo; lo marcado **POR FIJAR** se decide antes de registrar.

- **Estado:** borrador

## Hipótesis
- H1 (predicción del modelo local): |S| ≤ 2 en fase A (LLM) y en fase B (humanos).
- Hipótesis alternativa testada: S > 2 en fase B.

## Diseño
- Fase A: dos instancias del mismo modelo sin canal; ajustes a/a', b/b' de RNG independientes; respuesta ±1. Auditoría de pipeline: S > 2 implica fuga.
- Fase B: parejas en lugares distintos, ajustes de QRNG locales revelados a la vez dentro de una ventana menor que cualquier comunicación posible.
- Preguntas optimizadas con un piloto separado, fijadas antes del registro.

## Muestreo
- ~2.500 ensayos por combinación (~10.000 en total) para S = 2,1 vs 2, unilateral, potencia 0,8 (SE(S) ≈ 2/√n).

## Análisis
- Primario: S con IC; prueba unilateral contra 2. Bayes factor. **POR FIJAR:** prior y ventana temporal exacta.
