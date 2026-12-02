# Bengaluru Air Quality Pipeline

**Live dashboard:** https://bengaluru-air-quality.streamlit.app

An automated data pipeline that collects estimated air quality data for Bengaluru every day, stores it in a SQL database, and shows trends on a live dashboard.

## How it works

```
Open-Meteo API -> fetch_data.py -> SQLite database -> Streamlit dashboard
                  (GitHub Actions,   (air_quality.db)   (app.py)
                   runs daily)
```

1. `fetch_data.py` pulls hourly PM2.5, PM10, NO2 and ozone data from the Open-Meteo Air Quality API.
2. The data is saved into SQLite. `time` is the primary key, so re-running never creates duplicate rows.
3. A GitHub Actions workflow runs the script every day at 7:00 AM IST and commits the updated database.
4. `app.py` reads the database and displays it as a Streamlit dashboard.

## Tech used

Python, pandas, SQL (SQLite), GitHub Actions, Streamlit

## Early findings (first week of data)

- Estimated PM2.5 is highest in the early morning (around 6-7 AM) and at night, and lowest in the afternoon (around 1-3 PM).
- Daily averages varied a lot, from about 9 to 30 ug/m3, so air quality changed significantly within a single week.

## Limitations

- The data is model-based estimates, not readings from street-level sensors.
- Some of the most recent hours are forecasts, not measurements.

## Ideas for next steps

- Show past data and forecast in different colors
- Add weather data to test what drives the changes in air quality
- Add an AI feature to ask questions about the data in plain English

## Run it yourself

```
pip install requests pandas streamlit
python fetch_data.py
streamlit run app.py
```
