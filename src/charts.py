import numpy as np

#usabile solo con 2 città, per una futura 3a usare n = len(citta) e spessore = 0.8/n
def barplot(funz, citta: tuple, titolo, ylab, giorni_comuni, ax):

    spessore = 0.4
    x = np.arange(len(giorni_comuni))
    
    for m, c in enumerate(citta):

        #porto gli elementi in una lista
        dati = funz(c)
        y = [dati[el] for el in giorni_comuni]

        spostamento = (m - 0.5) * spessore
        
        ax.bar(x + spostamento, y, width=spessore, alpha=1, label=c)

    #per grafica, creo le etichette che rispecchino i giorni
    gg_tot = len(giorni_comuni)
    k = min(7, gg_tot)
    etichette = np.linspace(0, gg_tot - 1, k).round().astype(int)

    ax.set_title(titolo)
    ax.set_ylabel(ylab)
    ax.set_xticks(etichette)
    ax.set_xticklabels([giorni_comuni[z] for z in etichette], rotation=30, ha="right", rotation_mode="anchor")
    


def main():
    ...
 
if __name__ == "__main__":
    main()