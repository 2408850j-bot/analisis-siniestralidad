"""
analisis_siniestralidad.py
==========================
Análisis estadístico de la siniestralidad de una aseguradora por ramo,
a partir de los archivos CSV de la carpeta ``datos/`` de este mismo
repositorio (rutas relativas: el script localiza los datos junto a sí
mismo, por lo que corre desde cualquier carpeta y en cualquier equipo).

Indicadores calculados por ramo
--------------------------------
- Número de pólizas y de siniestros.
- Probabilidad empírica: pólizas con al menos un siniestro / pólizas.
- Frecuencia: siniestros por póliza.
- Severidad promedio: monto reclamado promedio por siniestro.
- Prima pura empírica: frecuencia x severidad (= reclamado / pólizas).
- Monto reclamado contra monto efectivamente pagado.
- Índice de siniestralidad: pagado / primas x 100 (indicador central
  de rentabilidad: más de 100 % significa que el ramo pagó más de lo
  que cobró).

Solo se usa la biblioteca estándar de Python (csv, collections y
pathlib), sin instalaciones adicionales.

Autora: Mya Camila Esquivel Villanueva
Licenciatura en Actuaría y Ciencia de Datos — UMSNH

Uso:
    python3 analisis_siniestralidad.py
"""

import csv
from collections import defaultdict
from pathlib import Path

# Los datos viven en ./datos junto a este script (ruta relativa al
# proyecto, nunca una ruta absoluta del equipo de la autora).
CARPETA_DATOS = Path(__file__).parent / "datos"


def leer_csv(nombre):
    """Lee un CSV de la carpeta de datos y devuelve una lista de dicts."""
    ruta = CARPETA_DATOS / nombre
    with ruta.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def dinero(valor):
    """Formatea un monto como $1,234.56."""
    return f"${valor:,.2f}"


def analizar(polizas, siniestros, pagos):
    """Calcula los indicadores de siniestralidad agrupados por ramo."""
    # Ramo de cada póliza y primas por ramo
    ramo_de_poliza = {p["poliza_id"]: p["ramo"] for p in polizas}
    polizas_por_ramo = defaultdict(int)
    primas_por_ramo = defaultdict(float)
    for p in polizas:
        polizas_por_ramo[p["ramo"]] += 1
        primas_por_ramo[p["ramo"]] += float(p["prima_anual"])

    # Siniestros por ramo: conteo, reclamado y pólizas afectadas
    siniestros_por_ramo = defaultdict(int)
    reclamado_por_ramo = defaultdict(float)
    polizas_con_siniestro = defaultdict(set)
    ramo_de_siniestro = {}
    for s in siniestros:
        ramo = ramo_de_poliza[s["poliza_id"]]
        ramo_de_siniestro[s["siniestro_id"]] = ramo
        siniestros_por_ramo[ramo] += 1
        reclamado_por_ramo[ramo] += float(s["monto_reclamado"])
        polizas_con_siniestro[ramo].add(s["poliza_id"])

    # Pagos por ramo (uniendo pagos -> siniestro -> ramo)
    pagado_por_ramo = defaultdict(float)
    for pg in pagos:
        pagado_por_ramo[ramo_de_siniestro[pg["siniestro_id"]]] += float(pg["monto_pago"])

    resultados = {}
    for ramo in polizas_por_ramo:
        n_pol = polizas_por_ramo[ramo]
        n_sin = siniestros_por_ramo[ramo]
        reclamado = reclamado_por_ramo[ramo]
        pagado = pagado_por_ramo[ramo]
        primas = primas_por_ramo[ramo]
        frecuencia = n_sin / n_pol
        severidad = reclamado / n_sin if n_sin else 0.0
        resultados[ramo] = {
            "polizas": n_pol,
            "siniestros": n_sin,
            "prob_empirica": len(polizas_con_siniestro[ramo]) / n_pol,
            "frecuencia": frecuencia,
            "severidad": severidad,
            "prima_pura": frecuencia * severidad,
            "reclamado": reclamado,
            "pagado": pagado,
            "primas": primas,
            "indice": (pagado / primas * 100) if primas else 0.0,
        }
    return resultados


def imprimir_tabla(resultados):
    """Imprime la tabla de indicadores por ramo, ordenada por índice."""
    encabezado = (
        f"{'RAMO':<15}{'PÓL':>4}{'SIN':>4}{'P.EMP':>7}{'FREC':>7}"
        f"{'SEVERIDAD':>13}{'RECLAMADO':>14}{'PAGADO':>14}"
        f"{'PRIMAS':>13}{'ÍNDICE %':>10}"
    )
    print(encabezado)
    print("-" * len(encabezado))
    orden = sorted(resultados.items(), key=lambda kv: -kv[1]["indice"])
    for ramo, r in orden:
        print(
            f"{ramo:<15}{r['polizas']:>4}{r['siniestros']:>4}"
            f"{r['prob_empirica']:>7.2f}{r['frecuencia']:>7.2f}"
            f"{dinero(r['severidad']):>13}{dinero(r['reclamado']):>14}"
            f"{dinero(r['pagado']):>14}{dinero(r['primas']):>13}"
            f"{r['indice']:>10.2f}"
        )


def main():
    polizas = leer_csv("polizas.csv")
    siniestros = leer_csv("siniestros.csv")
    pagos = leer_csv("pagos.csv")
    resultados = analizar(polizas, siniestros, pagos)

    print("=" * 101)
    print("ANÁLISIS DE SINIESTRALIDAD POR RAMO")
    print(f"Cartera: {len(polizas)} pólizas, {len(siniestros)} siniestros, "
          f"{len(pagos)} pagos registrados")
    print("=" * 101)
    imprimir_tabla(resultados)

    total_primas = sum(r["primas"] for r in resultados.values())
    total_pagado = sum(r["pagado"] for r in resultados.values())
    total_reclamado = sum(r["reclamado"] for r in resultados.values())
    indice_global = total_pagado / total_primas * 100

    print("\n" + "=" * 101)
    print("TOTALES DE LA CARTERA")
    print("=" * 101)
    print(f"Primas totales:            {dinero(total_primas)}")
    print(f"Total reclamado:           {dinero(total_reclamado)}")
    print(f"Total pagado:              {dinero(total_pagado)}")
    print(f"Índice de siniestralidad global: {indice_global:.2f} %")

    # Ramo con más siniestros y ramo con mayor índice
    ramo_frecuente = max(resultados, key=lambda k: resultados[k]["siniestros"])
    ramo_critico = max(resultados, key=lambda k: resultados[k]["indice"])

    print("\n" + "=" * 101)
    print("CONCLUSIONES")
    print("=" * 101)
    print(f"1. El ramo con más siniestros es {ramo_frecuente} "
          f"({resultados[ramo_frecuente]['siniestros']} siniestros, "
          f"{dinero(resultados[ramo_frecuente]['reclamado'])} reclamados): "
          "es un problema de FRECUENCIA, que se atiende con tarificación, "
          "deducibles y prevención.")
    print(f"2. El índice de siniestralidad más alto es el de {ramo_critico} "
          f"({resultados[ramo_critico]['indice']:,.2f} %): pagó "
          f"{dinero(resultados[ramo_critico]['pagado'])} contra solo "
          f"{dinero(resultados[ramo_critico]['primas'])} de primas. "
          "Pocos siniestros pero muy caros: es un problema de SEVERIDAD, "
          "que se atiende con inspección de riesgos y reaseguro.")
    print(f"3. La cartera completa pagó {dinero(total_pagado)} contra "
          f"{dinero(total_primas)} de primas (índice global de "
          f"{indice_global:.2f} %): con esta estructura la operación es "
          "deficitaria y requiere ajuste de tarifas por ramo.")
    print("4. VIDA no registra siniestros en el periodo (índice 0.00 %); "
          "su resultado no debe leerse como ganancia segura, sino como "
          "ausencia de reclamaciones en una muestra pequeña.")


if __name__ == "__main__":
    main()
