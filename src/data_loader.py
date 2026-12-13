"""Fungsi pemuatan dan validasi awal dataset Proyek B."""

from pathlib import Path
import pandas as pd
import requests


def load_lhb_turbine(csv_path: str | Path, turbine_name: str = "R80711") -> pd.DataFrame:
    """Memuat data SCADA turbin angin La Haute Borne dan membuang baris kosong."""
    df = pd.read_csv(csv_path)
    df["Date_time"] = pd.to_datetime(df["Date_time"], utc=True)
    turbine_df = (
        df[df["Wind_turbine_name"] == turbine_name]
        .set_index("Date_time")
        .sort_index()
    )
    return turbine_df.dropna(subset=["P_avg", "Ws_avg"]).copy()


def fetch_open_meteo_era5(
    lat: float,
    lon: float,
    start_date: str = "2024-01-01",
    end_date: str = "2024-12-31",
) -> pd.DataFrame:
    """Mengambil data kecepatan angin per jam (10m dan 100m) dari Open-Meteo ERA5."""
    url = (
        "https://archive-api.open-meteo.com/v1/archive"
        f"?latitude={lat}&longitude={lon}"
        f"&start_date={start_date}&end_date={end_date}"
        "&hourly=wind_speed_10m,wind_speed_100m"
    )
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    hourly = response.json()["hourly"]
    out = pd.DataFrame(hourly)
    out["time"] = pd.to_datetime(out["time"], utc=True)
    return out.set_index("time")
