#main
from src.coordinate import coord
from src.extract import previsioni
from src.transform import transform
from src.load import load
from src.utils import info

import sqlite3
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

    #trasformazione dati
    lista = transform(prev)

    #salvo nel df
    load(lista, citta)


#dovro chiedere prima le coordinate di una città, verificarle epoi chiedere la seconda
#così evito eventuali errori di battitura

def main():

    #chiedo le citta e ne ricavo le coordinate
    # print("Che città vuoi confrontare?")
    # citta = (input("Città A: ").strip(), input("Città B: ").strip())
    # giorni = int(input("Quanti giorni vuoi considerare (max 90)?")) per ora fixed
    citta = ("pordenone", "trieste")
    giorni = 30


    #vedo se i dati sono già stati scaricati
    for c in citta:
        if os.path.exists(f"data/{c}.db"):

            #vuoi aggiornare i dati
            yn = input(f"Vuoi aggiornare i dati di {c}? (y/n): ")
            if yn.lower() == "y": etl(c, giorni)

        #scarico i dati
        else: etl(c, giorni)


#-------------HO I DATI---------------:DDDDDDDDDDDDDDDD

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

    # giorni = np.linspace(1, 30, giorni * 24)
    # plt.plot(giorni, [_["Temperatura"] for _ in listA])
    # plt.plot(giorni, [_["Temperatura"] for _ in listB])
    # plt.axhline(y=valore_medio, color='r')
    # plt.axhline(y=valore_medio, color='b')



    plt.show()

    #print(f"Città A: {listA}")

if __name__ == "__main__":
    main()

