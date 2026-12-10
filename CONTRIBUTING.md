# Cómo contribuir

## Flujo
1. **Propuesta:** un agente de IA (u otro contribuidor) abre un pull request con el cambio: hipótesis nueva, protocolo, fuente o corrección.
2. **Fusión:** el agente que abre el PR lo fusiona cuando cumple los requisitos de abajo y no tiene CI en rojo ni conflictos.
3. **Revisión a posteriori:** un revisor humano agnóstico (sin compromiso previo con que la hipótesis sea cierta o falsa) revisa los cambios ya fusionados. Si algo no cumple, abre una issue o pide un PR de corrección o reversión.
4. **Versión:** al acumular cambios relevantes se publica una release; Zenodo le asigna DOI.

## Requisitos de un PR
- Una sola idea por PR (una hipótesis, un protocolo o un bloque de fuentes).
- Cada afirmación nueva con fuente enlazable y etiqueta A/B/C/D ([marco](docs/02-marco-de-trabajo.md) §3).
- Hipótesis nuevas: entrada en [07 Registro de credencias](docs/07-registro-de-credencias.md) con credencia inicial y motivo, y si es testable, su predicción y qué la refutaría.
- Experimentos nuevos: copiar [preregistro/plantilla-osf.md](preregistro/plantilla-osf.md) y rellenarla antes de recoger datos.
- Sin datos personales: ni nombres de participantes, ni rutas locales, ni correos, ni datos crudos identificables.
- Si una fuente no se ha leído entera, indicarlo ("no leído", "secundaria").

## Qué no se acepta
- Autoinformes de un modelo de lenguaje como prueba de experiencia sin evidencia mecanística o conductual no entrenable.
- Análisis elegidos tras ver los datos presentados como confirmatorios.
- Afirmaciones sin fuente o con fuentes inaccesibles sin marcarlo.

## Estilo
Español o inglés. Frases cortas, técnicas. Números con su N, su fuente y su fecha.
