"""Escribe una copia de ena2024_sitio_cultivo.csv con las columnas top3Regla e indiceMejorRegla de la regla vigente.

    python -I regla_vigente_csv.py <ena2024_sitio_cultivo.csv> <regla.json de regla_corregida.mts> <salida.csv>
"""

import csv
import json
import sys

ENA, REGLA, SALIDA = sys.argv[1:4]
regla = json.load(open(REGLA, encoding="utf-8"))
with open(ENA, encoding="utf-8-sig", newline="") as f, open(SALIDA, "w", encoding="utf-8-sig", newline="") as g:
    lector = csv.DictReader(f)
    escritor = csv.DictWriter(g, lector.fieldnames)
    escritor.writeheader()
    for fila in lector:
        r = regla.get(fila["sitio"])
        if r:
            fila["top3Regla"], fila["indiceMejorRegla"] = "|".join(r["top3"]), r["indiceMejor"]
        escritor.writerow(fila)
