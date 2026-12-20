#Codice per trovare le coordinate di una città 
#(per ora solo italiane)
#deve ritornare (lat, lon)

#codice che estrae i dati grazie all'api
import requests

def coord(citta, count=1, countryCode="IT") -> tuple[float, float]:
    url = "https://geocoding-api.open-meteo.com/v1/search"
    
    params = {
        "name": citta,
        "count": count,
        "countryCode": countryCode,
        "language": "it"
    }

    risposta = requests.get(url, params=params, timeout=10)
    risposta.raise_for_status()
    dati = risposta.json()

    risultati = dati.get("results")     #restituisce None in caso non ci siano citta
    if not risultati:
        raise ValueError(f"Nessuna località trovata per: {citta}")

    primo = risultati[0]
    #estraggo lat e lon

    if primo["name"].lower() == citta: 
        return primo["latitude"], primo["longitude"]
    else: raise ValueError

def main():
    coord("Pordenone")

if __name__ == "__main__":
    main()