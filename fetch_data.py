import sqlite3
import requests
import pandas as pd

DB_FILE = "air_quality.db"

def fetch_data():
    url = "https://air-quality-api.open-meteo.com/v1/air-quality"
    params = {
        "latitude": 12.9716,
        "longitude": 77.5946,
        "hourly": "pm10,pm2_5,nitrogen_dioxide,ozone",
        "timezone": "Asia/Kolkata",
        "past_days": 2,
    }
    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    df = pd.DataFrame(response.json()["hourly"])
    df["time"] = pd.to_datetime(df["time"]).dt.strftime("%Y-%m-%d %H:%M:%S")
    return df

def save_data(df):
    conn = sqlite3.connect(DB_FILE)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS readings (
            time TEXT PRIMARY KEY,
            pm10 REAL,
            pm2_5 REAL,
            nitrogen_dioxide REAL,
            ozone REAL
        )
    """)
    # INSERT OR REPLACE: new hours are added, existing hours are updated (no duplicates)
    conn.executemany(
        "INSERT OR REPLACE INTO readings VALUES (?, ?, ?, ?, ?)",
        df[["time", "pm10", "pm2_5", "nitrogen_dioxide", "ozone"]].values.tolist(),
    )
    conn.commit()
    total = conn.execute("SELECT COUNT(*) FROM readings").fetchone()[0]
    conn.close()
    print(f"Saved. Database now has {total} rows.")

if __name__ == "__main__":
    save_data(fetch_data())
