#main
from src.coordinate import coord
from src.extract import previsioni, pm
from src.transform import transform, trans_pm
from src.load import load, load_pm
from src.utils import info, wind, tabella_esiste, airquality, giorni_com, chiedi_citta
from src.charts import barplot

import pandas as pd
import matplotlib.pyplot as plt
import os
from pathlib import Path
from requests import RequestException

#funz per estrarre e salvare i dati su db
def etl(citta, giorni):
    try:
        #coordinate città
        cord = coord(citta)

        #estraggo i dati e metto in dict
        prev = previsioni(cord[0], cord[1], giorni)
        pre_pm = pm(cord[0], cord[1], giorni)

        #trasformazione dati
        lista = transform(prev)
        lista_pm = trans_pm(pre_pm)

        #salvo nel db
        load(lista, citta)
        load_pm(lista_pm, citta)

    except RequestException:
        print("Connessione API fallita.")
        raise SystemExit(1)


def main():

    #se non esiste, creo la cartella per il db
    Path("data").mkdir(exist_ok=True)

    #chiedo le citta e ne ricavo le coordinate
    print("Che città vuoi confrontare?")
    #se la città è la stessa prosegue ugualmente
    citta = (chiedi_citta("Città A: "), chiedi_citta("Città B: "))
    
    # giorni = int(input("Quanti giorni vuoi considerare (max 90)?")) per ora fixed
    giorni = 30


    #vedo se i dati sono già stati scaricati

    for c in citta:
        if (os.path.exists(f"data/{c}.db") and tabella_esiste(f"data/{c}.db", "pm")):

            #vuoi aggiornare i dati
            yn = input(f"Vuoi aggiornare i dati di {c}? (y/n): ")                
            if yn.lower() == "y": etl(c, giorni)
            
        #scarico i dati
        else: etl(c, giorni)


    giorni_comuni = giorni_com(citta) 

    if not giorni_comuni:
        print("Le città non hanno giorni in comune: riprovare o aggiornare i dati.")
        return
    
#-------------HO I DATI---------------

    #-----------TESTO-----------

    print("\n\n")
    for c in citta:

       inf = info(c)

       df = pd.DataFrame(inf)
       tabella = df.to_string(index=False)
       larghezza = max(len(riga) for riga in tabella.splitlines())

       titolo = c.upper()
       print(titolo.center(larghezza))
       print("-" * larghezza)
       print(tabella,"\n")
       
    #----------GRAFICI----------

    #setup grafici
    fig, ax = plt.subplots(1, 2, figsize=(10, 6), sharey=False)
    fig.suptitle("METEO E ARIA")

    #primo grafico (Velocità)
    barplot(wind, citta, "Velocità vento (km/h)", "km/h", giorni_comuni, ax[0])

    #secondo grafico (AirQuality PM10)
    barplot(airquality, citta, "Air Quality (PM10)", "µg/m³", giorni_comuni, ax[1])

    #figure
    handles, labels = ax[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper right")
    fig.tight_layout()
    plt.show()

if __name__ == "__main__":
    main()

