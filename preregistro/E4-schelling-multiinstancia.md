# Preregistro OSF: E4 IA multi-instancia: origen común vs campo común

Basado en [plantilla-osf.md](plantilla-osf.md) y en el protocolo de [docs/05-experimentos.md](../docs/05-experimentos.md). Campos prefijados desde el protocolo; lo marcado **POR FIJAR** se decide antes de registrar.

- **Estado:** borrador

## Hipótesis
- H1: coincidencia entre copias del mismo modelo > base de distribución marginal.
- H2: coincidencia copias idénticas > modelos distintos > humanos.
- H3: con etiqueta falsa de compañero, el sesgo sigue a la etiqueta.
- H4: T=0 vs T=1 separa determinismo de auto-modelado.

## Diseño
- Tareas Schelling clásicas (números, lugares, puntos focales) sin comunicación entre instancias.
- Condiciones: mismo modelo, modelos distintos, humanos, etiqueta falsa, T=0/T=1.

## Muestreo
- **POR FIJAR:** N instancias por condición y N humanos (potencia sobre diferencia de tasas).

## Análisis
- Primario: tasa de coincidencia por par vs coincidencia esperada si cada instancia sortea de su propia distribución.
- Fijar modelos y versiones exactas antes de correr.
