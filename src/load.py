#codice che carica i dati nel db
import sqlite3


#devo passargli le liste trasformate

def load(righe):

    con = sqlite3.connect("data/meteo.db")
    
    #cursore per muoversi nel db
    cur = con.cursor()     

    #creazione tabella se non esiste
    cur.execute("""CREATE TABLE IF NOT EXISTS meteo_30_giorni (
        Ora TEXT UNIQUE,
        Temperatura REAL,  
        Umidita REAL, 
        Precipitazioni REAL
        )"""
    )

    
    cur.executemany("""
    INSERT OR IGNORE INTO meteo_30_giorni (Ora, Temperatura, Umidita, Precipitazioni)
    VALUES(:Ora, :Temperatura, :Umidita, :Precipitazioni)
    """, righe)

    con.commit()
    con.close()


def main():
    load()

if __name__ == "__main__":
    main()