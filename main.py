#main
from src.coordinate import coord
from src.extract import previsioni
from src.transform import transform


#dovro chiedere prima le coordinate di una città, verificarle epoi chiedere la seconda
#così evito eventuali errori di battitura

def main():

    #chiedo le citta e ne ricavo le coordinate
    print("Che città vuoi confrontare?")
    cittaA = input("Città A: ").strip()
    cittaB = input("Città B: ").strip()

    #coordinate città
    coordA = coord(cittaA)
    coordB = coord(cittaB)

    #dizionari con dati
    giorni = 10     #giorni presi in considerazione
    prevA = previsioni(coordA[0], coordA[1], giorni)
    prevB = previsioni(coordB[0], coordB[1], giorni)

    #trasformazione dati
    listA = transform(prevA)
    listB = transform(prevB)


    print(f"Città A: {len(listA)}")

if __name__ == "__main__":
    main()

