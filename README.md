# Análisis de Drivers de Ingresos en un Entorno Industrial

## Contexto

Este proyecto analiza los principales factores que impactan los ingresos en un entorno industrial simulado, considerando variables operativas (disponibilidad, horas trabajadas, operarios, producción) y dinámica temporal.

## Datos

- Dataset sintético generado con lógica industrial realista
- Variables operativas y financieras
- Inclusión de ruido para representar variabilidad real
- Construcción de variables lag para capturar memoria temporal

## Metodología

- Regresión lineal interpretativa
- Split temporal (sin mezcla aleatoria)
- Análisis de coeficientes
- Evaluación con MAE y RMSE

## Resultados clave

- La disponibilidad operativa es el principal driver de ingresos
- Existe memoria de corto plazo con corrección temporal
- Las variables de volumen tienen impacto marginal menor
- El efecto de calidad presenta colinealidad y requiere análisis separado

## Limitaciones

- Dataset sintético
- Colinealidad entre variables operativas
- Suposición de relaciones lineales

## Conclusión

El modelo permite identificar drivers estructurales de ingresos y apoyar decisiones operativas, más que realizar predicciones exactas.

## Autor

Ernesto Rivera
