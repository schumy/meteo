#codice che carica i dati nel db
import sqlite3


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
        Precipitazioni REAL
        )
        """
    )

    
    cur.executemany("""
    INSERT OR IGNORE INTO meteo (Ora, Temperatura, Umidita, Precipitazioni)
    VALUES(:Ora, :Temperatura, :Umidita, :Precipitazioni)
    """, righe)

    con.commit()
    con.close()


def main():
    load()

if __name__ == "__main__":
    main()