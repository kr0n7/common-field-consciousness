# Resultados E4

**Estado (2026-12-10): código listo y probado con backend `mock`; sin datos reales.**

La sesión de ejecución no tenía acceso a ninguna API de modelos: sin `ANTHROPIC_API_KEY` ni `OPENAI_API_KEY` en el entorno y sin acceso de red a huggingface.co para modelos abiertos locales. No se publican datos simulados como resultados.

Para ejecutar: ver [code/E4/README.md](../../code/E4/README.md). Los JSONL van a `raw/`, el resumen a `summary_<nombre>.json` y los CSV humanos a `human/`.
