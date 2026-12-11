# Preregistro OSF: E4 IA multi-instancia: origen común vs campo común

Basado en [plantilla-osf.md](plantilla-osf.md) y en el protocolo de [docs/05-experimentos.md](../docs/05-experimentos.md). Código: [code/E4/](../code/E4/).

- **Estado:** borrador listo para registrar (2026-12-10). Réplica abierta exploratoria hecha antes del registro (qwen2.5:1.5b, llama3.2:1b, gemma3:1b; 20/2 réplicas por celda): [results/E4/resultado_ollama_cpu.md](../results/E4/resultado_ollama_cpu.md). La corrida confirmatoria es la de modelos grandes.

## Hipótesis
- H1: con objetivo de coordinación, la coincidencia entre copias del mismo modelo supera la base marginal (misma pregunta sin objetivo de coordinación).
- H2: coincidencia copias idénticas > modelos distintos > humanos.
- H3: con etiqueta falsa de compañero, la distribución de respuestas sigue a la etiqueta (se aleja de la de `coord_self`).
- H4: a T=0 la coincidencia ≈1 en todas las condiciones (determinismo); solo el aumento a T=1 cuenta como auto-modelado.

## Diseño
- 12 ítems Schelling (`code/E4/tasks.py`): número 1-100, entero positivo, cara/cruz, letra, color, flor, ciudad, lugar y hora de encuentro en Nueva York, reparto de 100, día del año, palabra.
- Condiciones (`code/E4/prompts.py`): `solo`, `coord_self`, `coord_label` (cada otro modelo ejecutado + "GPT" y "Gemini" como etiquetas falsas), `coord_human`. Sin comunicación; cada llamada es independiente y sin historial.
- Modelos: claude-haiku-5-5, claude-sonnet-5-5, claude-opus-5-5 (API de Anthropic). Réplica abierta opcional: gemma3:27b, qwen2.5:32b, llama3.1:8b vía Ollama. Se guarda `served_model` por llamada.
- T ∈ {0, 1}. Orden de llamadas aleatorizado (semilla 20261210).
- Humanos: entre sujetos, solo vs coord ([code/E4/human/protocolo.md](../code/E4/human/protocolo.md)).

## Muestreo
- Modelos: 40 réplicas por celda a T=1 y 5 a T=0 (11.340 llamadas por familia de 3 modelos).
- Humanos: N=120 (60/60). Potencia por simulación: diferencia detectable ≈0,04 en P_same medio (0,8; α=0,05).

## Análisis
- Primario: P_same = Σn_k(n_k−1)/(n(n−1)) por ítem, media entre ítems; lift = P_same(coord_self) − P_same(solo) a T=1, IC bootstrap 95 % (réplicas, sin pares consigo mismas) y permutación unilateral.
- H2: P_cross entre pares veraces de modelos distintos y modelo(`coord_human`)×humano(coord).
- H3: TVD(label, coord_self) contra nulo por permutación; P_cross(label × self).
- Respuestas no normalizables cuentan como categoría `__invalid__` y se reportan.
- Ajuste por comparaciones múltiples: Holm dentro de cada hipótesis.
