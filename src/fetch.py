import requests, pandas as pd

CITIES = {
 "Chennai": (13.0827, 80.2707), "Mumbai": (19.0760, 72.8777),
 "Delhi": (28.6139, 77.2090), "Bengaluru": (12.9716, 77.5946),
 "Hyderabad": (17.3850, 78.4867), "Kolkata": (22.5726, 88.3639),
 "Pune": (18.5204, 73.8567), "Ahmedabad": (23.0225, 72.5714),
 "Jaipur": (26.9124, 75.7873), "Kochi": (9.9312, 76.2673)}

def fetch(city, lat, lon, start, end):
    r = requests.get("https://archive-api.open-meteo.com/v1/archive", params={
        "latitude": lat, "longitude": lon, "start_date": start, "end_date": end,
        "daily": "temperature_2m_max,temperature_2m_min,temperature_2m_mean,precipitation_sum,wind_speed_10m_max",
        "timezone": "Asia/Kolkata"}, timeout=60)
    r.raise_for_status()
    d = pd.DataFrame(r.json()["daily"])
    d["city"] = city
    return d

if __name__ == "__main__":
    frames = [fetch(c, la, lo, "2024-01-01", "2026-11-30") for c, (la, lo) in CITIES.items()]
    pd.concat(frames).to_csv("data/raw_weather.csv", index=False)
    print("saved")