import sqlite3
from src.coordinate import coord
from requests import RequestException

#RITORNA LE INFORMAZIONI DELLA CITTA 
def info(citta) -> list:
    path = f"data/{citta}.db"
    with sqlite3.connect(path) as con:
        cur = con.cursor()
        cur.execute(
            """
            SELECT
                MIN(temperatura),
                MAX(temperatura),
                AVG(temperatura),
                MIN(umidita),
                MAX(umidita),
                AVG(umidita),
                MIN(precipitazioni),
                MAX(precipitazioni),
                SUM(precipitazioni),
                AVG(precipitazioni)
            FROM meteo;
            """
        )
        temp_min, temp_max, temp_avg, u_min, u_max, u_avg, mm_min, mm_max, mm_tot, mm_avg = cur.fetchone()
    
    inf = {
        "temp_min" : temp_min,
        "temp_max" : temp_max,
        "temp_avg" : round(temp_avg, 2),
        "u_min" : u_min,
        "u_max" : u_max,
        "u_avg" : round(u_avg, 2),
        "mm_min" : mm_min,
        "mm_max" : mm_max,
        "mm_tot" : mm_tot,
        "mm_avg" : round(mm_avg, 2)
    }

    return [
            {"metrica": "temperatura", "min": inf["temp_min"], "media": inf["temp_avg"], "max": inf["temp_max"]},
            {"metrica": "umidita", "min": inf["u_min"], "media": inf["u_avg"], "max": inf["u_max"]},
            {"metrica": "precipitazioni", "min": inf["mm_min"], "media": inf["mm_avg"], "max": inf["mm_max"], "totali": inf["mm_tot"], },
    ]

#ritorna la velocità del vento nei giorni
def wind(citta):
    path = f"data/{citta}.db"

    with sqlite3.connect(path) as conn:
        righe = conn.execute(
            """
            SELECT date(Ora), MAX(Vento) FROM meteo
            GROUP BY date(Ora)
            ORDER BY date(Ora)
            """
        ).fetchall()

    return dict(righe)

def airquality(citta):
    path = f"data/{citta}.db"

    with sqlite3.connect(path) as conn:
        righe = conn.execute(
            """
            SELECT date(Ora), MAX(Pm10) FROM pm
            GROUP BY date(Ora) 
            ORDER BY date(Ora)
            """
        ).fetchall()

    return dict(righe)

#ritorna il periodo delle misurazione salvate
def periodo(citta):
    path = f"data/{citta}.db"

    with sqlite3.connect(path) as conn:
            curr = conn.cursor()
            curr.execute(
                """
                SELECT date(Ora) FROM pm
                GROUP BY date(Ora) 
                ORDER BY date(Ora) DESC
                LIMIT(30)
                """
            )
            tmp = list(curr.fetchall())
            vett = [i[0] for i in tmp]

    return vett 

def tabella_esiste(path, nome_tabella):
    with sqlite3.connect(path) as conn:
        cur = conn.execute(
            "SELECT 1 FROM sqlite_master WHERE type='table' AND name=?",
            (nome_tabella,),
        )
    return cur.fetchone() is not None

#cerco i giorni in comune delle previsioni
def giorni_com(citta: tuple) -> list:

    #salvo in dict i giorni delle misurazioni delle due citta
    #e guardo da entrambe le tabelle
    dati = {c: set(wind(c)) & set(periodo(c)) for c in citta}

    #cerco solo quelli comuni
    return sorted(set.intersection(*dati.values()))

def chiedi_citta(stringa: str) -> str:
    while True:
        c = input(stringa).strip().lower()

        if not c:
            print("Inserire nome città.")
            continue

        try:
            coord(c)
            return c

        except ValueError:
            print(f"Città {c} non trovata, riprovare.")

        except RequestException:
            print("Problema di rete, riprovare.")
            raise SystemExit(1)

        
def main():
    print(airquality("pordenone"))
    

if __name__ == "__main__":
    main()