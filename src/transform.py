#codice che trasforma i dati estratti per rendere più facile il caricamento



def transform(prev) -> list:

    #lista di dizionari da ritornare
    ritorno = []

    #trasformo i dati grazzi e li metto in una lista
    for hour in range(len(prev["time"])):

        tmp = {"Ora" : prev["time"][hour],                       
            "Temperatura" : prev["temperature_2m"][hour],    
            "Umidita" : prev["relative_humidity_2m"][hour],  
            "Precipitazioni" : prev["precipitation"][hour],
            }

        ritorno.append(tmp)

    return ritorno

def main():
    print(len(transform()))

if __name__ == "__main__":
    main()