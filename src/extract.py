#codice che estrae i dati grazie all'api
import requests

def previsioni(lat=45.96, lon=12.66, past_d=1) -> dict:
    url = "https://api.open-meteo.com/v1/forecast"
    
    params = {
        #parametri da passare
        "latitude": lat,
        "longitude": lon,
        "timezone": "auto",
        "forecast_days": 0,      #massimo 16gg
        "past_days": past_d,        #masimo 92 gg

        #parametri ritornati (24xgg)
        #per quelli orai daily aggiungere mean e sum su precipitation
        "hourly": [
            "temperature_2m",
            "relative_humidity_2m",
            "precipitation",
            "wind_speed_10m"
        ]
    }

    risposta = requests.get(url, params=params, timeout=10)
    risposta.raise_for_status()
    dati = risposta.json()

    return dati["hourly"]

#estrazione dati polveri sottili (pm2_5 non utilizzato)
def pm(lat=45.96, lon=12.66, past_d=1):
    url = "https://air-quality-api.open-meteo.com/v1/air-quality"

    params = {
    "latitude": lat,
    "longitude": lon,
    "forecast_days" : 0,
    "hourly": ["pm10", "pm2_5"],
    "timezone": "auto",
    "past_days": past_d,

    }
    pm = requests.get(url, params, timeout=10)
    pm.raise_for_status()
    dati = pm.json()
    
    return dati["hourly"]

def main():
    ...

if __name__ == "__main__":
    main()