# E3.0 · Criterio C enmendado (enmienda 1): control del artefacto compartido

Enmienda: [preregistro, enmienda 1](../../../preregistro/E3.0-validacion-ubm.md) (post hoc, fijada antes de correr los controles). Código: `code/E3.0/aec_control.py`, control positivo `code/E3.0/test_control.py`.

## Resultado: criterio C enmendado **NO CUMPLE**

| Interacción, alfa | real z | pseudo z | p pseudo | p desplazamiento |
|---|---|---|---|---|
| AEC bruta (sin control) | 0,479 | 0,000 | <0,001 | <0,001 |
| (a) AEC parcial (sin orejas de ambos) | -0,003 | 0,001 | 0,92 | 0,58 |
| (b) parcial, excluidas 14 de 32 con \|r orejas\| > 0,3 | -0,005 | 0,001 | 0,93 | 0,81 |
| (c) parcial + covariable 50 Hz | -0,003 | 0,000 | 0,88 | 0,58 |

- La correlación de banda ancha entre las orejas de los dos miembros es alta en las díadas reales (mediana \|r\| 0,39) y nula en las pseudo (0,04). Es una fuente común de adquisición, sincronizada por el sello de tiempo.
- Al quitarla, desaparece todo el efecto en interacción, tanto presencial como online.
- En reposo queda una diferencia pequeña (z 0,035, p_pseudo < 0,001, p_shift 0,010).
- Especificidad: interacción − reposo = -0,039 (p 0,99). Lo que queda no es social.
- **Control positivo** (`control_positivo.txt`): con acoplamiento alfa conocido inyectado solo en C3/C4 de pseudo-díadas, la AEC parcial lo conserva (800 µV: bruta 0,85, parcial 0,95; 200 µV: 0,18 y 0,29). El control no borra un acoplamiento real limitado a C3/C4.
- Límite: si la actividad cerebral real llegara también a las orejas, el control la quitaría junto al artefacto. Con 4 canales no se puede separar.

## Consecuencia para E3
- En los datos Enophones no hay sincronía alfa entre cerebros detectable más allá del artefacto común.
- Requisitos para E3:
  - Registrar con un canal de referencia por persona y hacer la AEC parcial como análisis primario.
  - Usar dispositivos independientes, sin receptor, host ni alimentación compartidos.
  - Correr una sesión de prueba con maniquí o solución salina para medir el suelo del artefacto.
- El pipeline queda listo en lo técnico (control validado con verdad conocida). El criterio C no se cumple con estos datos.
