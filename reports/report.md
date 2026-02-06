# Reporte técnico  ds-02-sql-analytics — Reporte analítico (Chinook)

## 1) Contexto y objetivo

Este repositorio demuestra un flujo analítico reproducible donde **SQL es la fuente de verdad** para la construcción de KPIs y **pandas** se usa para verificación puntual (mismo grain) y visualización.  
El dataset **Chinook** representa una tienda digital (facturas, líneas de factura, clientes, pistas, artistas, etc.) y permite construir métricas típicas de revenue, actividad y concentración.

**Objetivo medible:** entregar un set de KPIs en SQL, verificados en Python, con figuras en `reports/figures/` y conclusiones interpretables.

---

## 2) Datos y granularidad (grain)

### Tablas clave
- `Invoice`: cabecera de factura (fecha, total, cliente).
- `InvoiceLine`: detalle (pista, cantidad, precio unitario).
- `Customer`: entidad cliente (segmentación básica).
- `Track/Album/Artist/Genre`: catálogo de productos musicales.

### Granos usados
- **Revenue mensual**: grain = mes (derivado de `Invoice.InvoiceDate`).
- **Revenue por cliente**: grain = `CustomerId` (agregación de facturas o líneas).
- Otras métricas posibles (según tus .sql): por país, por track, cohortes, LTV simple.

**Nota técnica (importante):** como la BD está adjunta en DuckDB como `chinook`, los SQL deben referenciar tablas como `chinook.Invoice`, `chinook.InvoiceLine`, etc., o definir una vista/SET para evitar errores de “tabla no existe”.

---

## 3) KPIs implementados (resumen conceptual)

Este repo está diseñado para soportar, como mínimo, estos grupos de KPIs:

1. **Ingresos por cliente**: ranking y concentración (quién aporta más).
2. **Ingresos mensuales**: tendencia, estacionalidad y outliers.
3. **Top productos (tracks)** por ingresos/unidades: mix de catálogo.
4. **Ingresos por país**: distribución geográfica.
5. **Cohortes simples** (primera compra → retención/recompra).
6. **LTV simple** (aprox.) basado en acumulado por cliente.

En la práctica, el reporte se sostiene en:
- Resultados producidos por SQL (`sql/*.sql`)
- Verificación con pandas (mismo grain y controles simples)
- Figuras generadas en `reports/figures`

---

## 4) Resultados y hallazgos (según las figuras generadas)

### 4.1 Ingresos mensuales — estabilidad con meses atípicos

![Ingresos mensuales](figures/monthly_revenue.png)

**Lectura principal:**
- La serie muestra un **nivel base muy estable** durante largos periodos, con ingresos cercanos a ~37 (unidades monetarias del dataset) en numerosos meses.
- Se observan **picos puntuales** que elevan el ingreso mensual por encima de ~50.
- Hay **caídas abruptas** (un mínimo cercano a ~24) y al menos otra caída importante alrededor de ~28.

**Interpretación técnica (lo más probable):**
- La estabilidad prolongada sugiere que el dataset Chinook es **controlado/sintético** o con patrones repetitivos; no es necesariamente una señal de “negocio real”, pero sí sirve para demostrar metodología.
- Los picos suelen explicarse por:
  - mayor cantidad de facturas ese mes (volumen), o
  - facturas con mayor `Total` (ticket promedio), o
  - combinación de ambas.
- Las caídas marcadas sugieren meses con:
  - poca actividad (menos facturas), o
  - menor ticket promedio, o
  - ambas.

**Qué deberías validar para cerrar el hallazgo con evidencia:**
- Descomposición:  
  **Revenue mensual = (# facturas) × (ticket promedio)**  
  Para cada mes:
  - `invoice_count`
  - `avg_total`
  - `revenue`

Esto convierte una lectura visual en un diagnóstico causal básico (volumen vs ticket).

---

### 4.2 Top 10 clientes por ingresos — baja concentración relativa

![Top 10 clientes por ingresos](figures/top_customers.png)

**Lectura principal:**
- El “top 10” está relativamente **cercano en valores**: el cliente #1 ronda ~50 y el #10 ronda ~42–43 (aprox.).
- La diferencia entre el #1 y el #10 es **moderada**, lo cual sugiere que **no hay un único cliente dominante**.

**Interpretación técnica:**
- Esto apunta a una **concentración baja o media** dentro del top 10: varios clientes contribuyen de forma similar.
- Para un análisis más sólido, lo correcto es cuantificar:
  - **participación del top 10** sobre el revenue total,
  - **participación del top 1 / top 3**,
  - (opcional) un índice tipo **HHI** (Herfindahl-Hirschman) sobre revenue por cliente.

**Qué haría el siguiente paso analítico:**
- Si el top 10 representa una gran porción del total, hay riesgo de dependencia.
- Si el top 10 representa una porción pequeña, el revenue está más distribuido.

---

## 5) Conclusiones ejecutivas

1. **La tendencia mensual está dominada por estabilidad**, con **eventos atípicos claros** (picos y caídas) que merecen explicación por volumen y ticket.
2. **El ranking de clientes muestra contribuciones similares** dentro del top 10, lo que sugiere **ausencia de un “cliente único” dominante**, aunque falta cuantificar la concentración contra el total.
3. La evidencia visual es consistente con un dataset de entrenamiento; el valor del repositorio es demostrar:
   - SQL como “single source of truth”
   - Validación cruzada mínima en pandas
   - Reporte reproducible y auditable

---

## 6) Limitaciones

- Chinook es un dataset de ejemplo; los patrones pueden ser artificiales.
- Sin segmentación adicional (país, tipo de producto, cohortes) la explicación de picos/caídas queda incompleta.
- Los gráficos actuales son correctos y legibles, pero conviene agregar:
  - tabla resumen mensual (conteo facturas, ticket promedio, revenue)
  - participación top N sobre total

---

## 7) Recomendaciones (para completar el repo “nivel portafolio”)

### 7.1 Métricas complementarias mínimas
1. **Revenue mensual + #facturas + ticket promedio** (misma figura o tabla adicional).
2. **Participación del top 10** sobre el total.
3. **Revenue por país** (top 10 países).
4. **Top tracks** por revenue (para “mix de producto”).

### 7.2 Calidad / trazabilidad
- Dejar explícito el “grain” de cada KPI en el README.
- Asegurar que los SQL referencien `chinook.*` para evitar errores de catálogo.
- Mantener una verificación pandas para 1–2 KPIs críticos (mismo grain).

---

## 8) Cómo reproducir (comandos)

> Asumiendo que ya tienes el entorno `.venv` activo y `chinook.sqlite` en `data/raw/`.

```powershell
python -m pip install -r requirements.txt
python -m ruff format .
python -m ruff check .
python -m scripts.build_report
jupyter lab
