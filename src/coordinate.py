#Codice per trovare le coordinate di una città 
#(per ora solo italiane)
#deve ritornare (lat, lon)

#codice che estrae i dati grazie all'api
import requests

def coord(citta, count=1, countryCode="IT") -> tuple[float, float]:
    url = "https://geocoding-api.open-meteo.com/v1/search?name=Berlin&count=10&language=en&format=json"
    
    params = {
        "name": citta,
        "count": count,
        "countryCode": countryCode,
        "language": "it"
    }

    risposta = requests.get(url, params=params, timeout=10)
    risposta.raise_for_status()
    dati = risposta.json()

    risultati = dati["results"][0]
    if not risultati:
        raise ValueError(f"Nessuna località trovata per: {citta}")
        
    #estraggo lat e lon
    return risultati["latitude"], risultati["longitude"]


def main():
    coord("Pordenone")

if __name__ == "__main__":
    main()