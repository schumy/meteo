#codice che estrae i dati grazie all'api
import requests

def previsioni(lat=45.96, lon=12.66, past_d=1) -> dict:
    url = "https://api.open-meteo.com/v1/forecast"
    
    params = {
        #parametri da passare
        "latitude": lat,
        "longitude": lon,
        "current_weather": True,
        "forecast_days": 0,      #massimo 16gg
        "past_days": past_d,        #masimo 92 gg

        #parametri ritornati (24xgg)
        #per quelli orai daily aggiungere mean e sum su precipitation
        "hourly": [
            "temperature_2m",
            "relative_humidity_2m",
            "precipitation"
        ]
    }

    risposta = requests.get(url, params=params, timeout=10)
    risposta.raise_for_status()
    dati = risposta.json()

    #per testing
    print("CHIAMATA API METEO FATTA")

    return dati["hourly"]

def main():
    diz = previsioni()
    print(diz)

if __name__ == "__main__":
    main()