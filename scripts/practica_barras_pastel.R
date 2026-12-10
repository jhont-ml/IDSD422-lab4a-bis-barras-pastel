# practica_barras_pastel.R — Práctica guiada 4a-bis (R)
# Completa los pasos marcados con TODO. Ejecuta desde la raíz del repositorio:
#   Rscript scripts/practica_barras_pastel.R
#
# Requiere: ggplot2, dplyr, scales.
#
# Reglas del buen gráfico que debes aplicar:
#   - título que diga qué se muestra
#   - ejes con unidades ("Días registrados", "Ventas (USD)")
#   - escala desde cero en las barras
#   - barras ordenadas por magnitud y horizontales para etiquetas largas
#   - pastel solo con 2–4 categorías y mensaje de proporción
#   - gráficos guardados como archivo en figuras/

library(ggplot2)
library(dplyr)
library(scales)

AZUL <- "#205080"; ORO <- "#8a6d1f"
dir.create("figuras", showWarnings = FALSE)


guardar <- function(p, nombre, width = 7, height = 4) {
  ggsave(file.path("figuras", paste0(nombre, ".png")),
         p, width = width, height = height, dpi = 150, bg = "white")
}


# ---------------------------------------------------------------------------
# TODO 1: carga de datos
# ---------------------------------------------------------------------------
ventas <- read.csv("data/ventas_diarias.csv")
str(ventas)
head(ventas)

# ---------------------------------------------------------------------------
# TODO 2: tablas de frecuencia por region y por sucursal
# ---------------------------------------------------------------------------
dias_region <- ventas |> count(region) |> mutate(prop = n / sum(n))
dias_suc <- ventas |> count(sucursal, region) |> mutate(prop = n / sum(n))
print(dias_region)
print(dias_suc)
# verificacion: 280 y 1
print(sum(dias_region$n))
print(sum(dias_region$prop))

# ---------------------------------------------------------------------------
# TODO 3: barras de dias por region
# ---------------------------------------------------------------------------
p <- ggplot(dias_region, aes(x = reorder(region, -n), y = n, fill = region)) +
  geom_col() +
  scale_fill_manual(values = c(Sierra = AZUL, Costa = ORO)) +
  labs(title = "Días de venta registrados por región (28/09–22/11/2026)",
       x = "Región", y = "Días registrados") +
  scale_y_continuous(limits = c(0, 200)) +
  theme_minimal()
guardar(p, "barras_dias_region")

# ---------------------------------------------------------------------------
# TODO 4: barras de dias por sucursal (horizontales)
# ---------------------------------------------------------------------------
# azul = Sierra, dorado = Costa
p <- ggplot(dias_suc, aes(x = n, y = sucursal, fill = region)) +
  geom_col() +
  scale_fill_manual(values = c(Sierra = AZUL, Costa = ORO)) +
  labs(title = "Días de venta registrados por sucursal (28/09–22/11/2026)",
       x = "Días registrados", y = NULL) +
  scale_x_continuous(limits = c(0, 60)) +
  theme_minimal()
guardar(p, "barras_dias_sucursal")

# ---------------------------------------------------------------------------
# TODO 5: volumen (dolares) por region y por sucursal
# ---------------------------------------------------------------------------
vol_region <- ventas |> group_by(region) |>
  summarise(dias = n(), ventas = sum(ventas)) |>
  mutate(pct_dias = dias / sum(dias) * 100,
         pct_volumen = ventas / sum(ventas) * 100,
         venta_media_dia = ventas / dias)
vol_suc <- ventas |> group_by(sucursal) |>
  summarise(ventas = sum(ventas)) |>
  mutate(prop = ventas / sum(ventas))

# ---------------------------------------------------------------------------
# TODO 6: barras de volumen
# ---------------------------------------------------------------------------
p <- ggplot(vol_region, aes(x = reorder(region, -ventas), y = ventas, fill = region)) +
  geom_col() +
  scale_fill_manual(values = c(Sierra = AZUL, Costa = ORO)) +
  labs(title = "Ventas totales por región (USD, 28/09–22/11/2026)",
       x = "Región", y = "Ventas (USD)") +
  scale_y_continuous(limits = c(0, 300000), labels = label_comma()) +
  theme_minimal()
guardar(p, "barras_volumen_region")

# horizontales y ordenadas, la mayor arriba
# azul = Sierra, dorado = Costa
p <- ggplot(vol_suc, aes(x = ventas, y = reorder(sucursal, ventas), fill = sucursal)) +
  geom_col(show.legend = FALSE) +
  scale_fill_manual(values = c("Guayaquil Centro" = ORO, "Guayaquil Norte" = ORO,
                               "Quito Norte" = AZUL, "Quito Sur" = AZUL, "Cuenca" = AZUL)) +
  labs(title = "Ventas totales por sucursal (USD, 28/09–22/11/2026)",
       x = "Ventas (USD)", y = NULL) +
  scale_x_continuous(limits = c(0, 150000), labels = label_comma()) +
  theme_minimal()
guardar(p, "barras_volumen_sucursal")

# ---------------------------------------------------------------------------
# TODO 7: pastel de region (base dias)
# ---------------------------------------------------------------------------
p <- ggplot(dias_region, aes(x = "", y = n, fill = region)) +
  geom_col(width = 1, color = "white") +
  coord_polar("y", start = 0) +
  geom_text(aes(label = percent(prop, accuracy = 0.1)),
            position = position_stack(vjust = 0.5), color = "white") +
  scale_fill_manual(values = c(Sierra = AZUL, Costa = ORO)) +
  labs(title = "Proporción de días por región (base: 280 días)") +
  theme_void()
guardar(p, "pastel_dias_region", width = 5, height = 4)

# ---------------------------------------------------------------------------
# TODO 8: pastel de sucursal (base dolares)
# ---------------------------------------------------------------------------
p <- ggplot(vol_suc, aes(x = "", y = ventas, fill = sucursal)) +
  geom_col(width = 1, color = "white") +
  coord_polar("y", start = 0) +
  geom_text(aes(label = percent(prop, accuracy = 0.1)),
            position = position_stack(vjust = 0.5)) +
  # tonos de dorado para la Costa y de azul para la Sierra
  scale_fill_manual(values = c("Guayaquil Centro" = ORO, "Guayaquil Norte" = "#c4a24a",
                               "Quito Norte" = "#4f7fb0", "Quito Sur" = "#7fa3c9",
                               "Cuenca" = "#adc6e0")) +
  labs(title = "Participación en ventas por sucursal (base: USD)") +
  theme_void()
guardar(p, "pastel_volumen_sucursal", width = 5, height = 4)

# ---------------------------------------------------------------------------
# TODO 9: tablas de referencia
# ---------------------------------------------------------------------------
print(vol_region)
print(vol_suc)

cat("Listo: revisa los gráficos en figuras/\n")
