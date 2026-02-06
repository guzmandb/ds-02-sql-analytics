# Datos

**Fuente:** Chinook Sample Database (SQLite).

## Pasos de descarga
1. Crear la carpeta `data/raw/`.
2. Descargar el archivo SQLite del dataset Chinook.
3. Guardarlo como `data/raw/chinook.sqlite`.

Opcional: ejecutar `python -m scripts.download_data`.

## Verificación
- Confirmar que existen las tablas `Invoice`, `InvoiceLine` y `Customer`.

## Estructura local sugerida
```text
data/
+- raw/chinook.sqlite
+- processed/
```

## Licencia del dataset
Consultar la licencia del repositorio oficial de Chinook.
