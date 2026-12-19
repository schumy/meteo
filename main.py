#main
from src.coordinate import coord
from src.extract import previsioni, pm
from src.transform import transform, trans_pm
from src.load import load, load_pm
from src.utils import info, wind, tabella_esiste, airquality

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os

#funz per estrarre e salvare i dati su db
def etl(citta, giorni):
    #coordinate città
    cord = coord(citta)

    #estraggo i dati e metto in dict
    prev = previsioni(cord[0], cord[1], giorni)
    pre_pm = pm(cord[0], cord[1], giorni)

    #trasformazione dati
    lista = transform(prev)
    lista_pm = trans_pm(pre_pm)

    #salvo nel df
    load(lista, citta)
    load_pm(lista_pm, citta)

#dovro chiedere prima le coordinate di una città, verificarle epoi chiedere la seconda
#così evito eventuali errori di battitura

def main():

    #chiedo le citta e ne ricavo le coordinate
    print("Che città vuoi confrontare?")
    citta = (input("Città A: ").strip(), input("Città B: ").strip())
    
    # giorni = int(input("Quanti giorni vuoi considerare (max 90)?")) per ora fixed
    # citta = ("pordenone", "trieste")
    giorni = 30


    #vedo se i dati sono già stati scaricati
    for c in citta:
        if (os.path.exists(f"data/{c}.db") and tabella_esiste(f"data/{c}.db", "pm")):

            #vuoi aggiornare i dati
            yn = input(f"Vuoi aggiornare i dati di {c}? (y/n): ")
            if yn.lower() == "y": etl(c, giorni)

        #scarico i dati
        else: etl(c, giorni)

    #formato data 2026-11-19T00:00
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

    n = len(citta)
    spessore = 0.8/n
    fig, ax = plt.subplots(1, len(citta), figsize=(10, 6), sharey=False)
    fig.suptitle("METEO E ARIA")

    #primo grafico (Velocità)
    for i, c in enumerate(citta):
        x = np.arange(1, 31)
        
        #porto gli elementi in una lista
        vel_vento_giorn = wind(c)
        y = [el[0] for el in vel_vento_giorn]

        spostamento = (i - (n - 1) / 2) * spessore

        ax[0].bar(x + spostamento, y, width=spessore, alpha=0.8, label=c)

    #secondo grafico (AirQuality PM10)
    for i, c in enumerate(citta):
            x = np.arange(1, 31)
            
            #porto gli elementi in una lista (di tuple)
            airqual = airquality(c)
            y = [el[0] for el in airqual]   #el[0] -> Pm10, el[1] -> Pm2_5
            spostamento = (i - (n - 1) / 2) * spessore
    
            ax[1].bar(x + spostamento, y, width=spessore, alpha=0.8, label=c)

    ax[0].set_title("Velocità vento (km/h)")
    ax[0].set_ylabel("km/h")
    ax[0].set_xlabel("Tempo (giorni)")
    ax[1].set_title("Qualità dell'aria (PM10)")
    ax[1].set_ylabel("µg/m³")
    ax[1].set_xlabel("Tempo (giorni)")
    
    handles, labels = ax[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper right")
    plt.show()

if __name__ == "__main__":
    main()

