# ds-02-sql-analytics

## Contexto y problema
Se necesitan métricas analíticas trazables en SQL para responder preguntas de negocio sin depender de transformaciones manuales. El dataset Chinook simula ventas de una tienda digital y permite construir KPIs con joins y funciones de ventana.

## Objetivo medible
Entregar un conjunto de métricas en SQL y un notebook que verifica los resultados con pandas.

## Nivel
Fundamental.

## Habilidades demostradas
- SQL analítico con CTEs y funciones de ventana.
- Trazabilidad de métricas con verificación cruzada.
- Organización de scripts SQL reutilizables.

## Dataset
- Fuente: Chinook Sample Database (SQLite).
- Licencia: según la fuente oficial.
- Obtención: ver `data/README.md` o usar `python -m scripts.download_data`.

## Metodología
1. Definición de la granularidad de hechos (líneas de factura).
2. Construcción de KPIs base (ingresos, tickets, clientes).
3. KPIs de top productos y clientes.
4. Cohortes simples por mes de primera compra.
5. Verificación en notebook con agregaciones equivalentes.

## Decisiones técnicas
- SQL como fuente de verdad para las métricas.
- DuckDB para ejecución local, evitando dependencias externas.
- Scripts SQL separados por tema para facilitar auditoría.

## Evaluación y validación
- Comparación de resultados SQL vs. pandas (mismo grain).
- Chequeos de conteo de filas y sumas de control.

## Riesgos y limitaciones
- Dataset sintético, no representa procesos reales de negocio.
- No se modelan cargas incrementales.
- Métricas acotadas a la estructura disponible en Chinook.

## Ejecución rápida (one-command build)
```powershell
.\scripts\quality_gate.ps1 -RunReport
```

## Ejecución paso a paso (PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m ruff check .
python -m scripts.build_report
jupyter lab
```

## Cómo generar reporte
1. Ejecutar `notebooks/01_principal.ipynb` para regenerar métricas y figuras.
2. Verificar `reports/figures/`.
3. Completar `reports/report.md` con resultados reales.
4. `scripts/build_report.py` valida la presencia del dataset antes del reporte.

## Estructura del repo
```text
ds-02-sql-analytics/
├─ notebooks/
├─ sql/
├─ src/
├─ scripts/
├─ data/
├─ reports/
├─ requirements.txt
├─ ruff.toml
├─ LICENSE
├─ CONTRIBUTING.md
├─ CHECKLIST_RELEASE.md
└─ .github/workflows/ci.yml
```

## Licencia
MIT.
