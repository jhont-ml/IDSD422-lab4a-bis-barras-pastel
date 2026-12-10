# Informe — Barras y pastel: reporte para gerencia (Práctica 4a-bis)

**Para:** Gerencia de RetailAndina S.A. · **De:** Equipo de Business Intelligence (Jhon Tiupul) · **Fecha:** 10/12/2026

## Resumen ejecutivo

Comparamos las dos regiones con dos bases distintas: **días registrados** (frecuencia) y **dólares vendidos** (volumen), del 28/09 al 22/11/2026. La Sierra tiene más días (168 de 280, 60 %) solo porque tiene 3 sucursales y la Costa 2. Pero por día la **Costa vende más: USD 2,212 contra USD 1,588 de la Sierra (≈ 39 % más)**. Para decidir dónde rinden mejor las tiendas hay que mirar dólares por día, no la cantidad de días.

## 1. Tablas de frecuencia

| Región | Frecuencia absoluta (días) | Frecuencia relativa |
|---|---:|---:|
| Sierra | 168 | 0.60 |
| Costa | 112 | 0.40 |
| **Total** | **280** | **1.00** |

| Sucursal | Región | Frecuencia absoluta (días) | Frecuencia relativa |
|---|---|---:|---:|
| Quito Norte | Sierra | 56 | 0.20 |
| Quito Sur | Sierra | 56 | 0.20 |
| Cuenca | Sierra | 56 | 0.20 |
| Guayaquil Centro | Costa | 56 | 0.20 |
| Guayaquil Norte | Costa | 56 | 0.20 |
| **Total** | | **280** | **1.00** |

Las absolutas suman 280 y las relativas 1.0, así que las tablas cierran. La frecuencia de días mide **cuántos registros (días-tienda) tiene cada categoría**, es decir la cobertura del dato; **no mide cuánto se vendió**. Como cada sucursal reporta los mismos 56 días, el 60 % de la Sierra solo refleja que tiene 3 de las 5 sucursales.

## 2. Barras de días

<img src="figuras/barras_dias_region.png" width="49%"> <img src="figuras/barras_dias_sucursal.png" width="49%">

**Por región:** la barra de la Sierra (168 días) es 1.5 veces la de la Costa (112), justo la proporción 3 a 2 de sucursales. Título con lo que se muestra y el periodo, eje Y "Días registrados" y escala desde cero.

**Por sucursal:** las cinco barras horizontales miden lo mismo (56 días): la cobertura es completa y pareja, no falta ningún día. Al estar empatadas, el orden por magnitud no cambia nada; las barras son horizontales para que los nombres largos se lean bien. El color indica la región (azul = Sierra, dorado = Costa) y se mantiene en todos los gráficos.

## 3. Días vs. volumen

| Región | Días | % días | Ventas (USD) | % volumen | Venta media por día (USD) |
|---|---:|---:|---:|---:|---:|
| Sierra | 168 | 60.0 % | 266,792 | 51.8 % | 1,588.0 |
| Costa | 112 | 40.0 % | 247,784 | 48.2 % | 2,212.4 |
| **Total** | **280** | **100 %** | **514,576** | **100 %** | **1,837.8** |

**Base días:** la Sierra tiene más (60 %). **Base dólares por día:** la Costa vende más, USD 2,212 por día contra USD 1,588 (≈ 39 % más). No coincide porque la frecuencia cuenta **cuántas tiendas reportan**, no **cuánto vende cada una**: la Sierra suma más días por tener una sucursal más, pero cada día vende menos. Por eso su ventaja baja de 60 % en días a solo 51.8 % en volumen.

## 4. Barras de volumen

<img src="figuras/barras_volumen_region.png" width="49%"> <img src="figuras/barras_volumen_sucursal.png" width="49%">

**Por región (base dólares):** la Sierra vende USD 266,792 y la Costa USD 247,784; la diferencia es de solo USD 19,008, mucho más pequeña que la de días. Eje "Ventas (USD)" con separador de miles y escala desde cero, para no exagerar la diferencia.

**Por sucursal (base dólares):** ordenadas de mayor a menor para leer el ranking: Guayaquil Centro (USD 130,917) y Guayaquil Norte (116,867) encabezan, seguidas de Quito Norte (108,537), Quito Sur (85,784) y Cuenca (72,471). Las dos sucursales de la Costa son las que más venden; Cuenca vende casi la mitad que Guayaquil Centro. Eje «Ventas (USD)» con separador de miles y escala desde cero.

## 5. Pasteles

<img src="figuras/pastel_dias_region.png" width="40%"> <img src="figuras/pastel_volumen_sucursal.png" width="48%">

- **Pastel por región (base días):** muestra 60 % Sierra y 40 % Costa. Con 2 categorías se lee fácil, pero **no aporta nada nuevo frente a las barras**: es el mismo dato en otro formato. Solo sirve si el mensaje es "qué parte del total" es cada región.
- **Pastel por sucursal (base dólares):** usa tonos de dorado para la Costa y de azul para la Sierra, igual que las barras. Aun así, con 5 porciones cuesta comparar ángulos. Guayaquil Norte (22.7 %) y Quito Norte (21.1 %) se diferencian en 1.6 puntos y a simple vista parecen iguales; sin los porcentajes no se sabría cuál es mayor. **Usaría las barras horizontales ordenadas de la sección 4**, donde el ranking se ve de inmediato.

## 6. Interpretación para gerencia

En días gana la Sierra (168, 60 %), pero eso pasa solo porque tiene 3 sucursales contra 2. En dólares por día gana la **Costa (USD 2,212 vs. 1,588)**, y sus dos tiendas son las de mayor venta. Cuando se reporte "qué región vende más" hay que declarar la base: **¿días o dólares?** Para decidir inversión o metas conviene usar venta por día y revisar por qué Cuenca y Quito Sur venden menos.

---
*Código:* `scripts/practica_barras_pastel.py` (Python) y `scripts/practica_barras_pastel.R` (R), se ejecutan desde la raíz y guardan las figuras en `figuras/`.
