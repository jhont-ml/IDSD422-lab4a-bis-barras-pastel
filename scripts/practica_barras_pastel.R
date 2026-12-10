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
str(ventas)       # 280 obs. de 5 variables
head(ventas)
print(table(ventas$sucursal))  # 56 dias por sucursal

# mismos colores que en Python: azul Sierra, dorado Costa
COLOR <- c(Sierra = AZUL, Costa = ORO)
region_de <- ventas |> distinct(sucursal, region)

# ---------------------------------------------------------------------------
# TODO 2: tablas de frecuencia por region y por sucursal
# ---------------------------------------------------------------------------
freq_region <- ventas |> count(region) |> mutate(prop = n / sum(n))
freq_sucursal <- ventas |> count(sucursal) |> mutate(prop = n / sum(n)) |>
  left_join(region_de, by = "sucursal")
print(freq_region)
print(freq_sucursal)

# verificacion: 280 y 1.0
cat("Suma region:", sum(freq_region$n), sum(freq_region$prop), "\n")
cat("Suma sucursal:", sum(freq_sucursal$n), sum(freq_sucursal$prop), "\n")

# ---------------------------------------------------------------------------
# TODO 3: barras de dias por region
# ---------------------------------------------------------------------------
p <- ggplot(freq_region, aes(x = reorder(region, -n), y = n, fill = region)) +
  geom_col(width = 0.6) +
  geom_text(aes(label = n), vjust = -0.5) +
  scale_fill_manual(values = COLOR, guide = "none") +
  scale_y_continuous(limits = c(0, 200)) +
  labs(title = "Días de venta registrados por región (28/09–22/11/2026)",
       x = "Región", y = "Días registrados") +
  theme_minimal()
guardar(p, "barras_dias_region", width = 6)

# ---------------------------------------------------------------------------
# TODO 4: barras de dias por sucursal (horizontales)
# ---------------------------------------------------------------------------
# todas tienen 56 dias, el orden queda empatado
p <- ggplot(freq_sucursal, aes(x = n, y = reorder(sucursal, n), fill = region)) +
  geom_col(width = 0.6) +
  geom_text(aes(label = n), hjust = -0.3) +
  scale_fill_manual(values = COLOR) +
  scale_x_continuous(limits = c(0, 60)) +
  labs(title = "Días de venta registrados por sucursal (28/09–22/11/2026)",
       x = "Días registrados", y = NULL, fill = "Región") +
  theme_minimal()
guardar(p, "barras_dias_sucursal")

# ---------------------------------------------------------------------------
# TODO 5: volumen (dolares) por region y sucursal
# ---------------------------------------------------------------------------
vol_region <- ventas |> group_by(region) |>
  summarise(dias = n(), ventas = sum(ventas)) |>
  mutate(pct_dias = dias / sum(dias) * 100,
         pct_volumen = ventas / sum(ventas) * 100,
         venta_media_dia = ventas / dias)
vol_sucursal <- ventas |> group_by(sucursal, region) |>
  summarise(ventas = sum(ventas), .groups = "drop") |>
  mutate(prop = ventas / sum(ventas))

# ---------------------------------------------------------------------------
# TODO 6: barras de volumen
# ---------------------------------------------------------------------------
p <- ggplot(vol_region, aes(x = reorder(region, -ventas), y = ventas, fill = region)) +
  geom_col(width = 0.6) +
  geom_text(aes(label = comma(ventas)), vjust = -0.5) +
  scale_fill_manual(values = COLOR, guide = "none") +
  scale_y_continuous(limits = c(0, 300000), labels = label_comma()) +
  labs(title = "Ventas totales por región (USD, 28/09–22/11/2026)",
       x = "Región", y = "Ventas (USD)") +
  theme_minimal()
guardar(p, "barras_volumen_region", width = 6)

# horizontales y ordenadas, la mayor arriba
p <- ggplot(vol_sucursal, aes(x = ventas, y = reorder(sucursal, ventas), fill = region)) +
  geom_col(width = 0.6) +
  geom_text(aes(label = comma(ventas)), hjust = -0.1, size = 3.2) +
  scale_fill_manual(values = COLOR) +
  scale_x_continuous(limits = c(0, 150000), labels = label_comma()) +
  labs(title = "Ventas totales por sucursal (USD, 28/09–22/11/2026)",
       x = "Ventas (USD)", y = NULL, fill = "Región") +
  theme_minimal()
guardar(p, "barras_volumen_sucursal")

# ---------------------------------------------------------------------------
# TODO 7: pastel de region (base dias)
# ---------------------------------------------------------------------------
p <- ggplot(freq_region, aes(x = "", y = n, fill = region)) +
  geom_col(width = 1, color = "white") +
  coord_polar("y") +
  geom_text(aes(label = percent(prop, accuracy = 0.1)),
            position = position_stack(vjust = 0.5), color = "white", size = 5) +
  scale_fill_manual(values = COLOR) +
  labs(title = "Proporción de días por región (base: 280 días)", fill = "Región") +
  theme_void()
guardar(p, "pastel_dias_region", width = 5, height = 5)

# ---------------------------------------------------------------------------
# TODO 8: pastel de sucursal (base dolares)
# ---------------------------------------------------------------------------
tonos <- c("Quito Norte" = AZUL, "Quito Sur" = "#4f7fb0", "Cuenca" = "#6f98c2",
           "Guayaquil Centro" = ORO, "Guayaquil Norte" = "#c4a24a")
p <- ggplot(vol_sucursal, aes(x = "", y = ventas, fill = reorder(sucursal, -ventas))) +
  geom_col(width = 1, color = "white") +
  coord_polar("y") +
  geom_text(aes(label = percent(prop, accuracy = 0.1)),
            position = position_stack(vjust = 0.5), color = "white", fontface = "bold") +
  scale_fill_manual(values = tonos) +
  labs(title = "Participación en ventas por sucursal (base: USD 514,576)",
       fill = "Sucursal") +
  theme_void()
guardar(p, "pastel_volumen_sucursal", width = 6, height = 5)

# ---------------------------------------------------------------------------
# TODO 9: tablas de referencia
# ---------------------------------------------------------------------------
cat("\nComparacion dias vs dolares por region\n")
print(as.data.frame(vol_region), digits = 6)
cat("\nVentas por sucursal (USD)\n")
print(as.data.frame(arrange(vol_sucursal, desc(ventas))), digits = 6)

cat("Listo: revisa los gráficos en figuras/\n")
