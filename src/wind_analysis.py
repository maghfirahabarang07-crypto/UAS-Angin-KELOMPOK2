import numpy as np
import pandas as pd


def add_wind_metrics(
    df: pd.DataFrame,
    wind_col: str = "Ws_avg",
    power_col: str = "P_avg",
    rated_power_kw: float | None = None,
) -> pd.DataFrame:
    """Menambahkan metrik dasar energi angin dan capacity factor (CF) ke DataFrame."""
    for col in (wind_col, power_col):
        if col not in df.columns:
            raise KeyError(f"Kolom '{col}' tidak ditemukan pada DataFrame.")

    out = df.dropna(subset=[wind_col, power_col]).copy()
    out["wind_speed_cubed"] = np.power(out[wind_col], 3)

    if rated_power_kw is not None:
        if rated_power_kw <= 0:
            raise ValueError("rated_power_kw harus lebih besar dari 0.")
        out["capacity_factor"] = out[power_col] / rated_power_kw

    return out


def summarize_wind_bins(
    df: pd.DataFrame,
    wind_col: str = "Ws_avg",
    power_col: str = "P_avg",
    bin_width: float = 1.0,
    max_wind: float = 25.0,
) -> pd.DataFrame:
    """Merangkum rata-rata dan standar deviasi daya per interval (bin) kecepatan angin."""
    if bin_width <= 0:
        raise ValueError("bin_width harus lebih besar dari 0.")

    clean = df.dropna(subset=[wind_col, power_col]).copy()
    bins = np.arange(0.0, max_wind + bin_width, bin_width)
    clean["wind_bin"] = pd.cut(clean[wind_col], bins=bins, right=False)

    return (
        clean.groupby("wind_bin", observed=False)[power_col]
        .agg(count="count", mean_power="mean", std_power="std")
        .reset_index()
    )
