from __future__ import annotations

import sys
from pathlib import Path


def main() -> None:
    repo_root = Path(__file__).resolve().parents[1]
    raw_dir = repo_root / "data" / "raw"
    db_path = raw_dir / "chinook.sqlite"

    if not db_path.exists():
        print("Falta el archivo requerido:")
        print(f"- {db_path}")
        print("Descarga el dataset y reintenta. Ejemplo: python -m scripts.download_data")
        sys.exit(1)

    figures_dir = repo_root / "reports" / "figures"
    report_path = repo_root / "reports" / "report.md"
    figures_dir.mkdir(parents=True, exist_ok=True)

    print("Checklist de reporte")
    print("1) Ejecutar notebooks/01_principal.ipynb")
    print("2) Verificar figuras en:", figures_dir)
    print("3) Completar:", report_path)


if __name__ == "__main__":
    main()
