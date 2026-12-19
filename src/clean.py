import pandas as pd

df = pd.read_csv("data/raw_weather.csv")
print("rows before:", df.shape[0])
print(df.isna().sum())
print("duplicates:", df.duplicated(["time", "city"]).sum())

df = df.rename(columns={"time": "date", "temperature_2m_max": "tmax",
    "temperature_2m_min": "tmin", "temperature_2m_mean": "tmean",
    "precipitation_sum": "rain_mm", "wind_speed_10m_max": "wind_max"})
df["date"] = pd.to_datetime(df["date"])
df = df.drop_duplicates(["date", "city"]).dropna(subset=["tmax", "tmin"])
df["rain_mm"] = df["rain_mm"].fillna(0)
df = df[df["tmax"].between(0, 55)]
df["temp_range"] = df["tmax"] - df["tmin"]
df["hot_day"] = (df["tmax"] >= 35).astype(int)
df["heavy_rain_day"] = (df["rain_mm"] >= 64.5).astype(int)
df["year"] = df["date"].dt.year
df["month"] = df["date"].dt.month
df.to_csv("data/clean_weather.csv", index=False)
print("rows after:", df.shape[0])