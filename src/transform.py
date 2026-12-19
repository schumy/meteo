#codice che trasforma i dati estratti per rendere più facile il caricamento

from src.extract import pm

def transform(prev) -> list:

    #lista di dizionari da ritornare
    ritorno = []

    #trasformo i dati grazzi e li metto in una lista
    for hour in range(len(prev["time"])):

        tmp = {"Ora" : prev["time"][hour],                       
            "Temperatura" : prev["temperature_2m"][hour],    
            "Umidita" : prev["relative_humidity_2m"][hour],  
            "Precipitazioni" : prev["precipitation"][hour],
            "Wind_speed_10m" : prev["wind_speed_10m"][hour]
            }

        ritorno.append(tmp)

    return ritorno

def trans_pm(prev):
    ritorno = []

    for hour in range(len(prev["time"])):
        tmp = {
            "Ora" : prev["time"][hour],
            "Pm10" : prev["pm10"][hour],
            "Pm2_5" : prev["pm2_5"][hour]
        }
        ritorno.append(tmp)
    
    return ritorno

def main():
    print(trans_pm(pm()))

if __name__ == "__main__":
    main()