from __future__ import annotations

from pathlib import Path

import duckdb
import pandas as pd


def connect_sqlite(db_path: Path) -> duckdb.DuckDBPyConnection:
    con = duckdb.connect()
    con.execute("INSTALL sqlite")
    con.execute("LOAD sqlite")
    con.execute(f"ATTACH '{db_path}' AS chinook (TYPE sqlite)")
    con.execute("SET schema='chinook';")
    return con


def read_sql_file(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def run_query(con: duckdb.DuckDBPyConnection, sql: str) -> pd.DataFrame:
    return con.execute(sql).df()


def load_table(con: duckdb.DuckDBPyConnection, table: str) -> pd.DataFrame:
    return con.execute(f"SELECT * FROM {table}").df()


def list_sql_files(sql_dir: Path) -> list[Path]:
    return sorted([p for p in sql_dir.glob("*.sql") if p.is_file()])
