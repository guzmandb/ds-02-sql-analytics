from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


def _ensure_parent(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)


def save_monthly_line(
    df: pd.DataFrame,
    x_col: str,
    y_col: str,
    output_path: Path,
    title: str,
) -> None:
    """
    Línea temporal con control de ticks para evitar labels encimados.
    Espera df[x_col] como string 'YYYY-MM' o similar.
    """
    _ensure_parent(output_path)

    data = df[[x_col, y_col]].copy()
    data[x_col] = data[x_col].astype(str)
    data = data.sort_values(x_col)

    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(data[x_col], data[y_col], marker="o", linewidth=1.5, markersize=3)

    n = len(data)
    step = max(1, n // 12)
    idx = list(range(0, n, step))
    ax.set_xticks(idx)
    ax.set_xticklabels(data[x_col].iloc[idx], rotation=45, ha="right")

    ax.set_title(title)
    ax.set_xlabel("Mes")
    ax.set_ylabel("Ingresos")
    ax.grid(True, axis="y", alpha=0.3)

    fig.tight_layout()
    fig.savefig(output_path, dpi=150)
    plt.close(fig)


def save_top_n_bar(
    df: pd.DataFrame,
    x_col: str,
    y_col: str,
    output_path: Path,
    title: str,
    n: int = 10,
) -> None:
    """
    Barras horizontales ordenadas y legibles.
    x_col: categoría (CustomerId o Nombre)
    y_col: valor (revenue)
    """
    _ensure_parent(output_path)

    data = df[[x_col, y_col]].copy()
    data[x_col] = data[x_col].astype(str)

    data = data.sort_values(y_col, ascending=False).head(n).sort_values(y_col, ascending=True)

    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.barh(data[x_col], data[y_col])

    ax.set_title(title)
    ax.set_xlabel("Ingresos")
    ax.set_ylabel("Cliente")
    ax.ticklabel_format(style="plain", axis="x")
    ax.grid(True, axis="x", alpha=0.3)

    fig.tight_layout()
    fig.savefig(output_path, dpi=150)
    plt.close(fig)
