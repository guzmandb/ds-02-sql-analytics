from __future__ import annotations

import argparse
import sys
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import urlretrieve

DEFAULT_URL = (
    "https://github.com/lerocha/chinook-database/raw/master/ChinookDatabase/"
    "DataSources/Chinook_Sqlite.sqlite"
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Descarga base Chinook en formato SQLite.")
    parser.add_argument("--url", default=DEFAULT_URL, help="URL del archivo Chinook SQLite")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    repo_root = Path(__file__).resolve().parents[1]
    raw_dir = repo_root / "data" / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)

    target = raw_dir / "chinook.sqlite"
    if target.exists():
        print("Ya existe:", target)
        return

    try:
        print("Descargando desde:", args.url)
        urlretrieve(args.url, target)
    except (URLError, HTTPError) as exc:
        print("No se pudo descargar el archivo.")
        print("Verifica conexión a internet y disponibilidad de la fuente.")
        print(f"Detalle: {exc}")
        sys.exit(1)

    print("Listo. Archivo en:", target)


if __name__ == "__main__":
    main()
