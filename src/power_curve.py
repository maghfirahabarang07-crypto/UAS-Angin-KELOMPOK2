import numpy as np
import pandas as pd


def cubic_power_curve(
    wind_speed: np.ndarray | pd.Series,
    rated_power_kw: float = 2050.0,
    rated_wind_speed: float = 12.0,
    cut_in_speed: float = 0.0,
) -> np.ndarray:
    """Menghitung estimasi daya turbin angin (kW) menggunakan model kurva kubik.

    Parameters
    ----------
    wind_speed : np.ndarray or pd.Series
        Kecepatan angin (m/s).
    rated_power_kw : float, default 2050.0
        Daya nominal/terpasang turbin (kW).
    rated_wind_speed : float, default 12.0
        Kecepatan angin nominal (m/s).
    cut_in_speed : float, default 0.0
        Batas bawah kecepatan angin mulai beroperasi (m/s).

    Returns
    -------
    np.ndarray
        Estimasi daya keluaran (kW) yang dibatasi pada rentang [0, rated_power_kw].
    """
    ws = np.asarray(wind_speed, dtype=float)
    ratio = np.clip((ws ** 3) / (rated_wind_speed ** 3), 0.0, 1.0)
    power = rated_power_kw * ratio
    power = np.where(ws < cut_in_speed, 0.0, power)
    return power


def calculate_power_curve_rmse(
    empirical_power_kw: np.ndarray | pd.Series,
    modeled_power_kw: np.ndarray | pd.Series,
) -> float:
    """Menghitung galat RMSE (kW) antara daya empiris dan daya model kurva daya.

    Parameters
    ----------
    empirical_power_kw : np.ndarray or pd.Series
        Nilai rata-rata daya aktual/empiris (kW).
    modeled_power_kw : np.ndarray or pd.Series
        Nilai daya hasil model (kW).

    Returns
    -------
    float
        Nilai Root Mean Squared Error (RMSE) dalam satuan kW.
    """
    emp = np.asarray(empirical_power_kw, dtype=float)
    mod = np.asarray(modeled_power_kw, dtype=float)
    return float(np.sqrt(np.mean((mod - emp) ** 2)))
