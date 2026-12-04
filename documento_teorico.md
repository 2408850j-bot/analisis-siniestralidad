# Documento Teórico y Metodológico
## Análisis de Siniestralidad por Ramo en Python

**Autora:** Mya Camila Esquivel Villanueva
**Programa:** Licenciatura en Actuaría y Ciencia de Datos — Universidad Michoacana de San Nicolás de Hidalgo (UMSNH)
**Producto asociado:** `analisis_siniestralidad.py` (Python 3, biblioteca estándar)

---

## 1. Problemática (el porqué)

Una aseguradora puede estar perdiendo dinero sin saber exactamente **dónde**. El resultado contable global mezcla ramos sanos con ramos quebrados, y la intuición ("se chocan muchos coches") no distingue entre un problema de **frecuencia** —demasiados siniestros— y uno de **severidad** —siniestros pocos pero carísimos—, que exigen respuestas de gestión opuestas. Diagnosticar mal es caro: subir todas las tarifas por igual castiga a los ramos rentables y no corrige a los deficitarios.

El problema que resuelve este proyecto es construir, a partir de los datos crudos de la operación (pólizas, siniestros y pagos), el diagnóstico estadístico mínimo y riguroso de la cartera, ramo por ramo, con indicadores definidos formalmente y calculados de manera reproducible por un programa.

## 2. Objetivo e impacto (el para qué)

**Objetivo general.** Analizar estadísticamente la siniestralidad de una cartera de seguros por ramo, calculando frecuencia, severidad, prima pura, probabilidad empírica e índice de siniestralidad, y traducir los números en conclusiones de gestión del riesgo.

**Objetivos específicos.**

- Estimar la probabilidad de siniestro de cada ramo a partir de la experiencia observada (probabilidad empírica).
- Descomponer el costo del riesgo en sus dos componentes actuariales: frecuencia y severidad.
- Comparar lo reclamado por los asegurados contra lo efectivamente pagado por la aseguradora.
- Medir la suficiencia de las primas con el índice de siniestralidad y detectar los ramos deficitarios.
- Automatizar el diagnóstico en un programa sin dependencias, reutilizable con cualquier cartera que comparta el formato de datos.

**Impacto esperado.** El análisis entrega a la dirección (y al actuario) el mapa de dónde se pierde el dinero y por qué: qué ramo necesita ajuste de tarifa, cuál necesita control de severidad (inspección, límites, reaseguro) y cuál está sano. Es el punto de partida de cualquier revisión tarifaria seria.

## 3. Fundamento teórico (el cómo conceptual)

### 3.1 El modelo frecuencia–severidad

En la teoría del riesgo, el costo total de los siniestros de una cartera se modela como una suma de un número aleatorio de reclamaciones de monto aleatorio. Su valor esperado se descompone en el producto de dos factores:

**E[costo por póliza] = frecuencia × severidad**

- **Frecuencia:** número esperado de siniestros por póliza en el periodo. Su estimador natural es siniestros observados ÷ pólizas expuestas.
- **Severidad:** costo esperado de un siniestro cuando ocurre. Su estimador natural es el promedio de los montos.

Esta descomposición es el corazón del análisis: dos ramos con el mismo costo total pueden necesitar tratamientos contrarios según qué factor lo explique.

### 3.2 Prima pura

La **prima pura** (o prima de riesgo) es el monto que, en promedio, debe cobrarse por póliza para cubrir exactamente el costo esperado de los siniestros, sin gastos ni utilidad: prima pura = frecuencia × severidad. Compararla con la prima realmente cobrada anticipa si un ramo está subtarificado. En este proyecto se calcula en su versión empírica, con los montos reclamados observados.

### 3.3 Probabilidad empírica

Cuando no se conoce el modelo probabilístico verdadero, la frecuencia relativa es el estimador clásico de la probabilidad: aquí, la proporción de pólizas de cada ramo que presentaron al menos un siniestro. Es el puente entre la estadística descriptiva y la valuación actuarial: esa probabilidad alimenta primas, reservas y evaluaciones de riesgo (en la cartera analizada vale 1.00 en AUTO, SALUD y GASTOS_MEDICOS; 0.67 en HOGAR y 0.00 en VIDA).

### 3.4 Índice de siniestralidad

El **índice (o razón) de siniestralidad** compara lo pagado en indemnizaciones con lo cobrado en primas en el mismo periodo:

**Índice = (total pagado ÷ total de primas) × 100**

- Índice < 100 %: el ramo cubre sus siniestros con las primas (antes de gastos).
- Índice > 100 %: el ramo paga más de lo que recauda; es deficitario y, sostenido en el tiempo, inviable sin ajuste.

Es el indicador de rentabilidad técnica más usado en la industria aseguradora y el criterio de ordenamiento de la tabla de resultados del programa.

### 3.5 Reclamado contra pagado

La diferencia entre el monto **reclamado** y el **pagado** refleja la operación real de la aseguradora: deducibles, topes de cobertura, ajustes de valuación y siniestros aún no liquidados. Analizar ambos montos evita dos errores: juzgar el riesgo solo por lo que piden los clientes o juzgar el costo solo por lo que ya salió de caja.

## 4. Metodología (el cómo práctico, paso a paso)

1. **Origen y preparación de los datos.** Se tomaron las tres tablas operativas del proyecto SINIESTROS DB (pólizas, siniestros y pagos) en formato CSV, con llaves que permiten unirlas: cada siniestro referencia su póliza y cada pago referencia su siniestro. Los datos son ficticios, de fines académicos, y representan una cartera pequeña de 14 pólizas.
2. **Unión de la información.** El programa construye el ramo de cada póliza y el ramo de cada siniestro, y atribuye cada pago al ramo del siniestro que lo originó. Esta atribución cuidadosa evita el error clásico de sumar primas duplicadas al unir tablas con relaciones uno a muchos.
3. **Cálculo de indicadores.** Para cada ramo se agregan conteos, sumas y promedios: pólizas, siniestros, probabilidad empírica, frecuencia, severidad, prima pura, reclamado, pagado, primas e índice de siniestralidad, además de los totales de la cartera.
4. **Presentación.** Los ramos se ordenan de mayor a menor índice de siniestralidad para que el diagnóstico se lea de lo más crítico a lo más sano, y los totales globales se imprimen por separado.
5. **Interpretación.** El programa genera conclusiones en texto que clasifican cada hallazgo como problema de frecuencia o de severidad y proponen la línea de acción actuarial correspondiente (tarificación y prevención en un caso; inspección y reaseguro en el otro).
6. **Reproducibilidad.** El cálculo usa solo la biblioteca estándar de Python y rutas relativas a la carpeta del proyecto: cualquiera puede clonar el repositorio, ejecutar un comando y obtener exactamente la misma tabla. Sustituyendo los CSV por otra cartera con las mismas columnas, el diagnóstico se repite sin tocar el código.

## 5. Resultados

| Ramo | Pólizas | Siniestros | Prob. empírica | Severidad prom. | Reclamado | Pagado | Primas | Índice |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| HOGAR | 3 | 2 | 0.67 | $172,500.00 | $345,000.00 | $317,000.00 | $21,900.00 | 1,447.49 % |
| AUTO | 6 | 9 | 1.00 | $77,944.44 | $701,500.00 | $531,500.00 | $82,100.00 | 647.38 % |
| GASTOS_MEDICOS | 2 | 3 | 1.00 | $60,333.33 | $181,000.00 | $136,800.00 | $44,300.00 | 308.80 % |
| SALUD | 2 | 2 | 1.00 | $44,500.00 | $89,000.00 | $62,000.00 | $34,100.00 | 181.82 % |
| VIDA | 1 | 0 | 0.00 | — | $0.00 | $0.00 | $21,400.00 | 0.00 % |
| **Total** | **14** | **16** | — | — | **$1,316,500.00** | **$1,047,300.00** | **$203,800.00** | **513.89 %** |

Las cifras coinciden con las obtenidas por las consultas SQL del proyecto SINIESTROS DB sobre los mismos datos, lo que valida cruzadamente ambos productos: la base de datos y este análisis llegan a los mismos indicadores por caminos independientes.

## 6. Conclusiones

- La descomposición frecuencia–severidad cambia el diagnóstico: AUTO concentra el conteo de siniestros (9 de 16) pero HOGAR concentra el daño económico relativo (índice de 1,447.49 %). Un solo indicador global habría ocultado ambas cosas.
- Con un índice global de 513.89 %, la cartera de ejemplo es técnicamente inviable: el ejercicio muestra que la tarificación no puede fijarse por intuición ni por promedio general, sino ramo por ramo y con datos.
- Automatizar el diagnóstico en un programa corto, sin dependencias y con datos intercambiables convierte un análisis de una sola vez en una herramienta de monitoreo continuo, que es como este tipo de revisión se hace en la práctica profesional.

## 7. Referencias

- Bowers, N. L. et al. (1997). *Actuarial Mathematics* (2.ª ed.). Society of Actuaries. (Modelo de riesgo individual y colectivo.)
- Klugman, S. A., Panjer, H. H. y Willmot, G. E. (2019). *Loss Models: From Data to Decisions* (5.ª ed.). Wiley. (Frecuencia, severidad y modelos agregados.)
- Documentación oficial de Python 3: módulos `csv` y `collections`. Python Software Foundation.
