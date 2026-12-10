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
    # cada sucursal debe tener 56 dias
    print(ventas.groupby("sucursal")["fecha"].count())

    # color por region, asi todos los graficos usan los mismos colores
    COLOR = {"Sierra": AZUL, "Costa": ORO}
    region_de = ventas.groupby("sucursal")["region"].first()

    # ------------------------------------------------------------------
    # TODO 2: tablas de frecuencia por region y por sucursal
    # ------------------------------------------------------------------
    freq_region = pd.DataFrame({
        "absoluta": ventas["region"].value_counts(),
        "relativa": ventas["region"].value_counts(normalize=True),
    })
    freq_sucursal = pd.DataFrame({
        "absoluta": ventas["sucursal"].value_counts(),
        "relativa": ventas["sucursal"].value_counts(normalize=True),
    })
    print("\nFrecuencia de dias por region")
    print(freq_region.round(3))
    print("\nFrecuencia de dias por sucursal")
    print(freq_sucursal.round(3))

    # verificacion: tienen que cerrar en 280 y 1.0
    print("Suma region:", freq_region["absoluta"].sum(), round(freq_region["relativa"].sum(), 3))
    print("Suma sucursal:", freq_sucursal["absoluta"].sum(), round(freq_sucursal["relativa"].sum(), 3))

    # ------------------------------------------------------------------
    # TODO 3: barras de dias por region
    # ------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(6, 4))
    freq_region["absoluta"].plot(kind="bar", ax=ax,
                                 color=[COLOR[r] for r in freq_region.index])
    ax.set_title("Días de venta registrados por región (28/09–22/11/2026)")
    ax.set_xlabel("Región")
    ax.set_ylabel("Días registrados")
    ax.set_ylim(0, 200)  # escala desde cero
    ax.tick_params(axis="x", rotation=0)
    # pongo el valor encima de cada barra
    for i, v in enumerate(freq_region["absoluta"]):
        ax.text(i, v + 4, str(v), ha="center")
    guardar(fig, "barras_dias_region")

    # ------------------------------------------------------------------
    # TODO 4: barras de dias por sucursal (horizontales)
    # ------------------------------------------------------------------
    # todas tienen 56 dias, asi que el orden queda empatado
    dias_suc = freq_sucursal["absoluta"].sort_values()
    fig, ax = plt.subplots(figsize=(7, 4))
    dias_suc.plot(kind="barh", ax=ax,
                  color=[COLOR[region_de[s]] for s in dias_suc.index])
    ax.set_title("Días de venta registrados por sucursal (28/09–22/11/2026)")
    ax.set_xlabel("Días registrados")
    ax.set_ylabel("")
    ax.set_xlim(0, 60)
    for i, v in enumerate(dias_suc):
        ax.text(v + 0.5, i, str(v), va="center")
    guardar(fig, "barras_dias_sucursal")

    # ------------------------------------------------------------------
    # TODO 5: volumen (dolares) por region y por sucursal
    # ------------------------------------------------------------------
    vol_region = ventas.groupby("region")["ventas"].sum().sort_values(ascending=False)
    vol_sucursal = ventas.groupby("sucursal")["ventas"].sum().sort_values()

    # tabla comparativa dias vs dolares
    comparacion = pd.DataFrame({
        "dias": freq_region["absoluta"],
        "pct_dias": freq_region["relativa"] * 100,
        "ventas_usd": vol_region,
        "pct_volumen": vol_region / vol_region.sum() * 100,
    })
    comparacion["venta_media_dia"] = comparacion["ventas_usd"] / comparacion["dias"]

    # separador de miles para los ejes en dolares
    miles = FuncFormatter(lambda x, pos: f"{x:,.0f}")

    # ------------------------------------------------------------------
    # TODO 6: barras de volumen
    # ------------------------------------------------------------------
    # por region, ordenadas de mayor a menor
    fig, ax = plt.subplots(figsize=(6, 4))
    vol_region.plot(kind="bar", ax=ax, color=[COLOR[r] for r in vol_region.index])
    ax.set_title("Ventas totales por región (USD, 28/09–22/11/2026)")
    ax.set_xlabel("Región")
    ax.set_ylabel("Ventas (USD)")
    ax.set_ylim(0, 300000)
    ax.yaxis.set_major_formatter(miles)
    ax.tick_params(axis="x", rotation=0)
    for i, v in enumerate(vol_region):
        ax.text(i, v + 5000, f"{v:,.0f}", ha="center")
    guardar(fig, "barras_volumen_region")

    # por sucursal: horizontales y ordenadas (la mayor arriba)
    fig, ax = plt.subplots(figsize=(7, 4))
    vol_sucursal.plot(kind="barh", ax=ax,
                      color=[COLOR[region_de[s]] for s in vol_sucursal.index])
    ax.set_title("Ventas totales por sucursal (USD, 28/09–22/11/2026)")
    ax.set_xlabel("Ventas (USD)")
    ax.set_ylabel("")
    ax.set_xlim(0, 150000)
    ax.xaxis.set_major_formatter(miles)
    for i, v in enumerate(vol_sucursal):
        ax.text(v + 1500, i, f"{v:,.0f}", va="center")
    guardar(fig, "barras_volumen_sucursal")

    # ------------------------------------------------------------------
    # TODO 7: pastel de region (2 categorias, base dias)
    # ------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(5, 5))
    freq_region["absoluta"].plot(kind="pie", ax=ax, autopct="%.1f%%", startangle=90,
                                 colors=[COLOR[r] for r in freq_region.index],
                                 textprops={"color": "white", "fontsize": 12},
                                 wedgeprops={"edgecolor": "white"})
    ax.set_ylabel("")
    ax.set_title("Proporción de días por región (base: 280 días)")
    ax.legend(freq_region.index, loc="lower center", ncol=2, bbox_to_anchor=(0.5, -0.08))
    guardar(fig, "pastel_dias_region")

    # ------------------------------------------------------------------
    # TODO 8: pastel de sucursal (5 categorias, base dolares)
    # ------------------------------------------------------------------
    # tonos de azul para Sierra y de dorado para Costa (mismos colores base)
    tonos = {"Quito Norte": AZUL, "Quito Sur": "#4f7fb0", "Cuenca": "#6f98c2",
             "Guayaquil Centro": ORO, "Guayaquil Norte": "#c4a24a"}
    vol_pastel = vol_sucursal.sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(6, 6))
    # uso ax.pie directo para poder cambiar el color del texto de los %
    _, _, porcentajes = ax.pie(vol_pastel, labels=vol_pastel.index, autopct="%.1f%%",
                               startangle=90, counterclock=False,
                               colors=[tonos[s] for s in vol_pastel.index],
                               wedgeprops={"edgecolor": "white"})
    for t in porcentajes:
        t.set_color("white")
        t.set_fontweight("bold")
    ax.set_title("Participación en ventas por sucursal (base: USD 514,576)")
    guardar(fig, "pastel_volumen_sucursal")

    # ------------------------------------------------------------------
    # TODO 9: tablas de referencia
    # ------------------------------------------------------------------
    print("\nComparacion dias vs dolares por region")
    print(comparacion.round(1))
    print("\nVentas por sucursal (USD)")
    print(pd.DataFrame({
        "ventas_usd": vol_pastel,
        "pct_volumen": (vol_pastel / vol_pastel.sum() * 100).round(1),
        "venta_media_dia": (vol_pastel / 56).round(1),
    }))
    print("\nGraficos generados:", len(list(SALIDA.glob("*.png"))))

    print(f"Listo: revisa los gráficos en {SALIDA}/")


if __name__ == "__main__":
    main()
