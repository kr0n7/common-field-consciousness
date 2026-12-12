# E4 · Schelling coordination between AI instances

Protocol: [docs/05-experimentos.md](../../docs/05-experimentos.md) · Preregistration: [preregistro/E4-schelling-multiinstancia.md](../../preregistro/E4-schelling-multiinstancia.md)

Contribution relative to Tan et al. 2026 (identical copies collude more than mixtures): human condition, T=0 vs T=1 and false partner label.

## Files
- `tasks.py`: 12 Schelling items (numbers, places, focal points) and answer normalisers.
- `prompts.py`: conditions `solo` (marginal baseline), `coord_self`, `coord_label` (named partner: truthful if it is another real model, false if the partner is the model itself or a model not run, such as GPT/Gemini), `coord_human`.
- `run.py`: run with backend `anthropic`, `openai` (compatible API: OpenAI, Ollama, llama.cpp, vLLM) or `mock` (pipeline test only; not data).
- `analyze.py`: P_same, P_cross, coord−solo lift, TVD, 95 % bootstrap CI (resampled replicates without self-pairs) and permutation test.
- `config.json` (Claude Haiku/Sonnet/Opus 5.5) and `config_local.json` (Gemma/Qwen/Llama via Ollama).
- `human/protocolo.md`: human condition.

## Usage
```bash
pip install anthropic
export ANTHROPIC_API_KEY=...          # or OPENAI_BASE_URL=http://localhost:11434/v1 for Ollama
python run.py --config config.json --dry-run   # 11,340 calls
python run.py --config config.json
python analyze.py ../../results/E4/raw/'*.jsonl' claude
```

## Preregistered reading
- **H1:** `lift coord-solo` > 0 at T=1 (CI excludes 0) = the model shifts its choice towards a focal point when it knows it is coordinating, rather than just repeating its mode.
- **H2:** P_same(coord_self) > P_cross(truthful pair of different models) > P_cross(model→human) and P_same(human coord).
- **H3:** with a false label, TVD(label, self) > permutation null and P_cross(label × self) < P_same(self) = the bias follows the label.
- **H4:** at T=0 P_same≈1 in every condition (determinism); only the lift at T=1 counts as self-modelling.
