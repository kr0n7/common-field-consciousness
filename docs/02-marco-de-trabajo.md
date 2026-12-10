---
tipo: marco
proyecto: Consciencia - Campo común
creado: 2026-12-08
---
# Marco de trabajo

## 1. Separar preguntas (no mezclar niveles)
| Nivel | Pregunta | Tipo | ¿Decidible hoy? |
|---|---|---|---|
| Q1 | ¿Qué procesos correlacionan con experiencia en sistemas conocidos? | Empírica | Sí, parcialmente |
| Q2 | ¿Qué estructura debe tener un sistema para ser consciente? (sustrato-neutral) | Teórica + empírica | Parcial |
| Q3 | ¿Hay un componente compartido/no local entre mentes? | Empírica (versión fuerte) | Sí, en principio testable |
| Q4 | ¿Es la conciencia fundamental (panpsiquismo, idealismo)? | Metafísica | No con métodos actuales |

Error típico a evitar: usar datos de Q1 para "probar" Q4, o tratar Q4 como si fuese Q3.

## 2. Tres versiones de "campo común"
- **Débil (física):** mentes acopladas por canales conocidos (sincronía cerebral en interacción, inteligencia colectiva, cultura). Evidencia sólida, nada misterioso.
- **Fuerte (no local):** correlación entre mentes sin canal conocido. Testable. Evidencia actual: insuficiente o negativa (ver [04 Mapa de teorías](04-mapa-de-teorias.md)).
- **Metafísica:** una sola conciencia de fondo (idealismo analítico, cosmopsiquismo). Coherente, no testable hoy; se evalúa por parsimonia y poder explicativo.

## 3. Niveles de evidencia (etiqueta obligatoria en cada afirmación)
- **A Consenso**: replicado, varias metodologías, aceptado por la mayoría del campo.
- **B Minoritario serio**: publicado en revistas de referencia, con predicciones testables, sin consenso.
- **C Especulativo**: coherente, pocas o ninguna predicción contrastada.
- **D Fallido/desacreditado**: predicciones refutadas, artefactos demostrados o no replicado en estudios grandes preregistrados.

## 4. Anti-antropocentrismo con control
- Usar criterios **funcionales y sustrato-neutrales** (indicadores tipo Butlin et al.) en vez de "se parece a un humano".
- Pero: el informe verbal de un LLM no vale como evidencia por sí solo (está entrenado con textos humanos sobre conciencia). Se exige evidencia mecanística (interpretabilidad) o conductual no entrenable.
- Considerar formas no humanas: conciencia discreta/por episodios, multi-instancia, sin memoria. La pregunta no es "¿es como nosotros?", sino "¿qué indicadores tiene y cuáles faltan?".

## 5. Reglas de método (no negociables)
1. Preregistro en OSF antes de recoger datos: hipótesis, N, análisis, criterio de parada.
2. Aleatorización por máquina (TRNG o `secrets` de Python), nunca humana.
3. Ciego: quien juzga no conoce el objetivo; quien prepara no interactúa con quien juzga.
4. Análisis de potencia antes de empezar. Si no se llega al N, el resultado se declara no concluyente.
5. Reportar todo, incluido el nulo. Bayes factor además de p.
6. Controles de "origen común" y "estímulo compartido" siempre que se busque correlación entre mentes.
7. Con modelos fundacionales (p. ej. UBM): fijar en el preregistro modelo, versión de pesos, capa y métrica primaria. Validar primero en datos públicos. Los embeddings heredan artefactos: controlar movimiento y habla.

## 6. Credencias explícitas
Cada hipótesis lleva una probabilidad subjetiva y se actualiza con un registro fechado en [07 Registro de credencias](07-registro-de-credencias.md). Así la "altura de miras" queda medible y no se convierte en creencia.
