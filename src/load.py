#codice che carica i dati nel db
import sqlite3
from src.utils import tabella_esiste, airquality
from src.transform import trans_pm
from src.extract import pm

#devo passargli le liste trasformate

#righe sono le osservazioni della lista (singolo dizionario)
#qui ci entro quando voglio SOVRASCRIVERE o CREARE un nuovo db
def load(righe: list, citta):

    path = f"data/{citta}.db"
    con = sqlite3.connect(path)
    
    #cursore per muoversi nel db
    cur = con.cursor()     

    #elimina tabella se esiste
    cur.execute("DROP TABLE IF EXISTS meteo")

    #creazione tabella se non esiste
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS meteo (
        Ora TEXT UNIQUE,
        Temperatura REAL,  
        Umidita REAL, 
        Precipitazioni REAL,
        Vento REAL
        )
        """
    )

    #INSERT -> colonne tabella
    #VALUES -> chiavi dizionario
    cur.executemany("""
    INSERT OR IGNORE INTO meteo (Ora, Temperatura, Umidita, Precipitazioni, Vento)  
    VALUES(:Ora, :Temperatura, :Umidita, :Precipitazioni, :Wind_speed_10m)
    """, righe)

    con.commit()
    con.close()

    print(f"DATI {citta.upper()} AGGIORNATI")


def load_pm(righe: list, citta):

    path = f"data/{citta}.db"

    #controllo tabella pm
    

    with sqlite3.connect(path) as con:
    
        #cursore per muoversi nel db
        cur = con.cursor()     

        #elimina tabella se esiste
        cur.execute("DROP TABLE IF EXISTS pm")

        #creazione tabella se non esiste
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS pm (
            Ora TEXT UNIQUE,
            Pm10 REAL,  
            Pm2_5 REAL
            )
            """
        )

        #INSERT -> colonne tabella
        #VALUES -> chiavi dizionario
        cur.executemany("""
        INSERT OR IGNORE INTO pm (Ora, Pm10, Pm2_5)  
        VALUES(:Ora, :Pm10, :Pm2_5)
        """, righe)
            

        print(f"PM DI {citta.upper()} AGGIORNATI")


def main():
    #load_pm(trans_pm(pm()), "pordenone")
    vet = airquality("pordenone")
    print(vet)

if __name__ == "__main__":
    main()