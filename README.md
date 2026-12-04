# Análisis de Siniestralidad por Ramo en Python

Análisis estadístico de la cartera de una aseguradora con **Python y solo su biblioteca estándar**: lee las pólizas, los siniestros y los pagos desde archivos CSV y calcula por ramo la **frecuencia**, la **severidad**, la **probabilidad empírica**, la **prima pura**, el monto **reclamado contra pagado** y el **índice de siniestralidad**, cerrando con conclusiones de gestión de riesgo en texto.

> **Autora:** Mya Camila Esquivel Villanueva — Licenciatura en Actuaría y Ciencia de Datos, UMSNH.
> El fundamento estadístico y la metodología están en [`documento_teorico.md`](documento_teorico.md).
> Los datos provienen del proyecto [SINIESTROS DB](https://github.com/2408850j-bot/siniestros-db): son la misma cartera, aquí en formato CSV para su análisis.

---

## 📋 Contenido del repositorio

| Archivo | Descripción |
|---|---|
| `analisis_siniestralidad.py` | Producto principal: lee los CSV, calcula los indicadores por ramo e imprime la tabla de resultados y las conclusiones. |
| `documento_teorico.md` | Documento teórico y metodológico del proyecto. |
| `datos/polizas.csv` | 14 pólizas con ramo, suma asegurada y prima anual. |
| `datos/siniestros.csv` | 16 siniestros con causa, monto reclamado, monto aprobado y estado. |
| `datos/pagos.csv` | 12 pagos de indemnización asociados a los siniestros. |

## 📐 Indicadores calculados

| Indicador | Definición |
|---|---|
| Probabilidad empírica | Pólizas del ramo con al menos un siniestro ÷ total de pólizas del ramo. |
| Frecuencia | Número de siniestros ÷ número de pólizas del ramo. |
| Severidad promedio | Monto reclamado total ÷ número de siniestros del ramo. |
| Prima pura empírica | Frecuencia × severidad (equivale al monto reclamado por póliza). |
| Índice de siniestralidad | Total pagado ÷ total de primas × 100. Más de 100 % = el ramo pagó más de lo que cobró. |

## ✅ Requisitos

- **Python 3.8 o superior**, sin instalar nada más: el script usa únicamente `csv`, `collections`, `pathlib` y funciones base.
- Los archivos de `datos/` deben conservarse junto al script; las rutas son **relativas al proyecto** (el script localiza la carpeta `datos/` junto a sí mismo), así que corre igual en cualquier equipo y desde cualquier carpeta.

## ▶️ Instrucciones de ejecución paso a paso

1. Clona o descarga este repositorio y entra a su carpeta:
   ```bash
   git clone https://github.com/2408850j-bot/analisis-siniestralidad.git
   cd analisis-siniestralidad
   ```
2. Ejecuta el análisis:
   ```bash
   python3 analisis_siniestralidad.py
   ```
   (En Windows puede ser `python analisis_siniestralidad.py`.)
3. La salida muestra la tabla por ramo, los totales de la cartera y las conclusiones. Los valores correctos con los datos incluidos son:

   | Ramo | Siniestros | Reclamado | Pagado | Primas | Índice |
   |---|---:|---:|---:|---:|---:|
   | HOGAR | 2 | $345,000.00 | $317,000.00 | $21,900.00 | **1,447.49 %** |
   | AUTO | 9 | $701,500.00 | $531,500.00 | $82,100.00 | **647.38 %** |
   | GASTOS_MEDICOS | 3 | $181,000.00 | $136,800.00 | $44,300.00 | **308.80 %** |
   | SALUD | 2 | $89,000.00 | $62,000.00 | $34,100.00 | **181.82 %** |
   | VIDA | 0 | $0.00 | $0.00 | $21,400.00 | **0.00 %** |
   | **Total** | **16** | **$1,316,500.00** | **$1,047,300.00** | **$203,800.00** | **513.89 %** |

4. Para analizar otra cartera, basta sustituir los tres CSV de `datos/` por archivos con las mismas columnas: el script no tiene ningún valor fijo de la muestra.

## 🔎 Conclusiones que arroja el análisis

- **AUTO es un problema de frecuencia:** 9 de los 16 siniestros de la cartera. Se atiende con tarificación por perfil, deducibles y prevención.
- **HOGAR es un problema de severidad:** solo 2 siniestros, pero un incendio y una inundación bastaron para pagar 14.5 veces lo cobrado en primas. Se atiende con inspección de riesgos y reaseguro.
- **La cartera es deficitaria en conjunto** (índice global 513.89 %): las primas actuales no cubren las indemnizaciones, por lo que la tarificación por ramo debe revisarse con estos indicadores.
- **VIDA sin siniestros no es "ganancia":** es ausencia de reclamaciones en una muestra pequeña; su prima debe juzgarse con horizontes más largos.

## 🛠️ Tecnologías

`Python 3` · Biblioteca estándar (`csv`, `collections`, `pathlib`) · Estadística descriptiva · Análisis actuarial de siniestralidad

## 📄 Autoría

Proyecto de autoría propia. Los datos son ficticios, generados con fines académicos, y coinciden con los del proyecto SINIESTROS DB de este mismo portafolio para mostrar la continuidad entre la gestión de datos y su análisis.
