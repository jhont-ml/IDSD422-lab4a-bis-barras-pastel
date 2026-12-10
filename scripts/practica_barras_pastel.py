# practica_barras_pastel.py — Práctica guiada 4a-bis (Python)
# Completa los pasos marcados con TODO. Ejecuta desde la raíz del repositorio:
#   python scripts/practica_barras_pastel.py
#
# Requiere: pandas, matplotlib.
#
# Reglas del buen gráfico que debes aplicar:
#   - título que diga qué se muestra
#   - ejes con unidades ("Días registrados", "Ventas (USD)")
#   - escala desde cero en las barras
#   - barras ordenadas por magnitud y horizontales para etiquetas largas
#   - pastel solo con 2–4 categorías y mensaje de proporción
#   - gráficos guardados como archivo en figuras/

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # permite ejecutar sin pantalla

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.ticker import FuncFormatter

AZUL, ORO = "#205080", "#8a6d1f"
SALIDA = Path("figuras")
SALIDA.mkdir(exist_ok=True)


def guardar(fig, nombre):
    """Guarda la figura como PNG y libera la memoria."""
    fig.tight_layout()
    fig.savefig(SALIDA / f"{nombre}.png", dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def main():
    # ------------------------------------------------------------------
    # TODO 1: carga de datos
    # ------------------------------------------------------------------
    ventas = pd.read_csv("data/ventas_diarias.csv")
    print(ventas.shape)  # (280, 5)
    print(ventas.head())

    # ------------------------------------------------------------------
    # TODO 2: tablas de frecuencia por region y por sucursal
    # ------------------------------------------------------------------
    dias_region = ventas["region"].value_counts()
    dias_suc = ventas["sucursal"].value_counts()

    print("-- Dias por region ---")
    print(pd.DataFrame({
        "dias": dias_region,
        "proporcion": (dias_region / dias_region.sum()).round(3)
    }))
    print("-- Dias por sucursal ---")
    print(pd.DataFrame({
        "dias": dias_suc,
        "proporcion": (dias_suc / dias_suc.sum()).round(3)
    }))
    # verificacion: tiene que dar 280 y 1.0
    print("Total:", dias_region.sum(), (dias_region / dias_region.sum()).sum())

    # ------------------------------------------------------------------
    # TODO 3: barras de dias por region
    # ------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(6, 3.8))
    dias_region.plot(kind="bar", color=[AZUL, ORO], ax=ax)
    ax.set_title("Días de venta registrados por región (28/09–22/11/2026)")
    ax.set_xlabel("Región")
    ax.set_ylabel("Días registrados")
    ax.set_ylim(0, 200)  # escala desde cero
    ax.tick_params(axis="x", rotation=0)
    guardar(fig, "barras_dias_region")

    # ------------------------------------------------------------------
    # TODO 4: barras de dias por sucursal (horizontales porque los nombres son largos)
    # ------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(6, 3.8))
    # todas tienen 56 dias, las ordeno por nombre; azul = Sierra, dorado = Costa
    dias_suc.sort_index().plot(kind="barh", color=[AZUL, ORO, ORO, AZUL, AZUL], ax=ax)
    ax.set_title("Días de venta registrados por sucursal (28/09–22/11/2026)")
    ax.set_xlabel("Días registrados")
    ax.set_ylabel("")
    ax.set_xlim(0, 60)
    guardar(fig, "barras_dias_sucursal")

    # ------------------------------------------------------------------
    # TODO 5: volumen (dolares) por region y por sucursal
    # ------------------------------------------------------------------
    vol_region = ventas.groupby("region")["ventas"].sum().sort_values(ascending=False)
    vol_suc = ventas.groupby("sucursal")["ventas"].sum().sort_values()

    # tabla comparativa dias vs dolares
    comparacion = pd.DataFrame({
        "dias": dias_region,
        "pct_dias": (dias_region / dias_region.sum() * 100).round(1),
        "ventas": vol_region,
        "pct_volumen": (vol_region / vol_region.sum() * 100).round(1),
        "venta_media_dia": (vol_region / dias_region).round(1)
    })

    # separador de miles para el eje
    miles = FuncFormatter(lambda x, pos: f"{x:,.0f}")

    # ------------------------------------------------------------------
    # TODO 6: barras de volumen
    # ------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(6, 3.8))
    vol_region.plot(kind="bar", color=[AZUL, ORO], ax=ax)
    ax.set_title("Ventas totales por región (USD, 28/09–22/11/2026)")
    ax.set_xlabel("Región")
    ax.set_ylabel("Ventas (USD)")
    ax.set_ylim(0, 300000)
    ax.yaxis.set_major_formatter(miles)
    ax.tick_params(axis="x", rotation=0)
    guardar(fig, "barras_volumen_region")

    # horizontales y ordenadas, la que mas vende queda arriba
    fig, ax = plt.subplots(figsize=(6, 3.8))
    # orden: Cuenca, Quito Sur, Quito Norte, Guayaquil Norte, Guayaquil Centro
    vol_suc.plot(kind="barh", color=[AZUL, AZUL, AZUL, ORO, ORO], ax=ax)
    ax.set_title("Ventas totales por sucursal (USD, 28/09–22/11/2026)")
    ax.set_xlabel("Ventas (USD)")
    ax.set_ylabel("")
    ax.set_xlim(0, 150000)
    ax.xaxis.set_major_formatter(miles)
    guardar(fig, "barras_volumen_sucursal")

    # ------------------------------------------------------------------
    # TODO 7: pastel de region (2 categorias, base dias)
    # ------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(5, 4))
    dias_region.plot(kind="pie", autopct="%.1f%%", startangle=90, counterclock=False,
                     colors=[AZUL, ORO], ax=ax)
    ax.set_title("Proporción de días por región (base: 280 días)")
    ax.set_ylabel("")
    guardar(fig, "pastel_dias_region")

    # ------------------------------------------------------------------
    # TODO 8: pastel de sucursal (5 categorias, base dolares)
    # ------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(5, 4))
    # tonos de dorado para la Costa y de azul para la Sierra, igual que en las barras
    # orden: Guayaquil Centro, Guayaquil Norte, Quito Norte, Quito Sur, Cuenca
    vol_suc.sort_values(ascending=False).plot(kind="pie", autopct="%.1f%%", startangle=90,
                                              counterclock=False, ax=ax,
                                              colors=[ORO, "#c4a24a", "#4f7fb0", "#7fa3c9", "#adc6e0"])
    ax.set_title("Participación en ventas por sucursal (base: USD)")
    ax.set_ylabel("")
    guardar(fig, "pastel_volumen_sucursal")

    # ------------------------------------------------------------------
    # TODO 9: tablas de referencia
    # ------------------------------------------------------------------
    print("-- Dias vs dolares por region ---")
    print(comparacion)
    print("-- Ventas por sucursal (USD) ---")
    tabla_suc = pd.DataFrame({
        "ventas": vol_suc,
        "pct_volumen": (vol_suc / vol_suc.sum() * 100).round(1)
    })
    print(tabla_suc.sort_values("ventas", ascending=False))

    print(f"Listo: revisa los gráficos en {SALIDA}/")


if __name__ == "__main__":
    main()
