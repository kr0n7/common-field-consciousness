# Resultados E8

- [validacion.md](validacion.md): E8-A simulado (2026-12-10). Tabla por modelo y potencia. Datos completos en `validacion.json`.
- [resultado_llm.md](resultado_llm.md): corrida real LLM (`ensayos_llm.csv`, `chsh_llm.json`, `piloto.json`, `preguntas_fijadas.json`).
- `prueba_seca_stub.*`: prueba en seco de `llm_trials.py` con un respondedor determinista (S ≈ 0, compatible con modelo local).

## Conclusiones
1. Modelos locales (origen común, ruido, memoria, salida compartida) dan S ≤ 2; tasa de S > 2 en la frontera exacta ≈ 5 % (nominal).
2. Control positivo: S = 2√2 detectado al 100 %; S = 2,1 con potencia 0,90 a 2.500 ensayos/combinación (0,8 con ~2.000).
3. Fugas con señalización, RNG sesgado y postselección (marcada o silenciosa) se marcan como INVÁLIDO en ≥ 98 % de réplicas; falsas invalidaciones ≈ 2-4 %.
4. Una fuga que no altere marginales (tipo caja PR) o una fuente que conozca los ajustes solo se detecta si S > 2√2. Con S ≤ 2√2 parecen un resultado limpio: la validez de E8-B depende del aislamiento por diseño, no del análisis.
5. Corrida real con dos instancias de qwen2.5:1.5b (10.000 ensayos, 2026-12-10): S = −0,38, juego 45 % (límite local 75 %), auditoría limpia. Ver [resultado_llm.md](resultado_llm.md).
- [resultado_faseB.md](resultado_faseB.md): E8-B sin participantes (2026-12-11): simulación humana y potencia ([faseB/](faseB/)), pipeline para personas (`code/E8/humanos/`) y variante con agentes LLM que conocen el juego ([agentes/](agentes/)).

6. E8-B: con S = 2,1, cualquier tasa de lapsos ≥ 1 % contada como derrota deja la potencia en 0; enmienda: ensayos sin límite de tiempo. Agentes LLM con las reglas y con pacto: 0/20 superan el 75 %; 17/20 juegan la peor estrategia (25 %).
