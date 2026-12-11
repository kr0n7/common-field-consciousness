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
Pipeline validado por simulación (E8-A): [code/E8/](../code/E8/), resultados en [results/E8/validacion.md](../results/E8/validacion.md).
- Primario: juego CHSH, victoria si x·y = signo(a,b); bajo modelo local P(ganar) ≤ 3/4 por ensayo aun con memoria ⇒ p = P(Bin(n, 3/4) ≥ victorias), unilateral, α = 0,05. Ensayos perdidos cuentan como derrota.
- Secundario: S con IC 95 % (bootstrap estratificado por combinación), z unilateral contra 2; BF10 con H0: S = 2 y H1: S ~ U(2, 2√2) (propuesta).
- Auditoría (α = 0,01, Bonferroni por bloque); cualquier fallo invalida la sesión: no-señalización en marginales, uniformidad e independencia de ajustes, tasa de pérdidas > 5 % u heterogénea, ensayos registrados < plan, S > 2√2.
- Muestreo: potencia 0,8 para S = 2,1 con ~2.000 ensayos por combinación; se mantienen 2.500 (potencia 0,90) por margen frente a pérdidas.
- Requisitos de diseño (no detectables estadísticamente): ajustes generados localmente y revelados tras registrar la respuesta; sellos temporales en ambos lados; nº de ensayos fijado antes de empezar.
- Preguntas de fase A fijadas por piloto con regla cerrada (2026-12-10, [results/E8/preguntas_fijadas.json](../results/E8/preguntas_fijadas.json)); resultado fase A: [results/E8/resultado_llm.md](../results/E8/resultado_llm.md).
- **Enmienda 1 (2026-12-11, propuesta antes de cualquier dato humano; [results/E8/resultado_faseB.md](../results/E8/resultado_faseB.md)):** con S = 2,1 el margen sobre 3/4 es 0,0125 y cada 1 % de lapsos contados como derrota resta ~0,008 por lado: con ≥ 1 % la potencia es 0 para cualquier N. Cambios: (1) sin límite de tiempo por ensayo y respuesta forzada (sin lapsos; el abandono sigue contando como derrota); (2) muestra = 25 parejas × 400 ensayos, fijadas antes de empezar; (3) sin feedback durante la sesión; (4) cliente [code/E8/humanos/cliente.html](../code/E8/humanos/cliente.html) offline con ajuste local y cadena de hashes; cada lado envía su sello final antes de ver nada del otro; ingesta [code/E8/humanos/ingesta.py](../code/E8/humanos/ingesta.py): pareja con cadena o sello roto = INVÁLIDA y sus ensayos cuentan como derrota. Al no haber ventana temporal, la separación es por aislamiento (dispositivos sin red, sellos), no relativista.
- **POR FIJAR:** preguntas de fase B (piloto humano aparte).
