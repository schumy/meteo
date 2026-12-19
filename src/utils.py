import sqlite3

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

#ritorna il numero di giorni nel quale è stato superato il limite
def wind(citta):
    path = f"data/{citta}.db"

    with sqlite3.connect(path) as conn:
        curr = conn.cursor()
        curr.execute(
            """
            SELECT MAX(Vento) FROM meteo
            GROUP BY date(Ora)    
            """
        )
        vett = curr.fetchall()

    return vett


def airquality(citta):
    path = f"data/{citta}.db"

    with sqlite3.connect(path) as conn:
        curr = conn.cursor()
        curr.execute(
            """
            SELECT MAX(Pm10), MAX(Pm2_5) FROM pm
            GROUP BY date(Ora) 
            """
        )
        vett = curr.fetchall()

    return vett 

# fig, axis = plt.subplots(1, len(citta), figsize=(10, 6), sharey=True)
# fig.suptitle("VENTO")

# for c, ax in zip(citta, axis):
#     x = np.arange(1, 31)

#     #porto gli elementi in una lista
#     vel_vento_giorn = wind(c)
#     y = [el[0] for el in vel_vento_giorn]

#     ax.bar(x, y)
#     ax.set_title(c.title())

def tabella_esiste(path, nome_tabella):
    with sqlite3.connect(path) as conn:
        cur = conn.execute(
            "SELECT 1 FROM sqlite_master WHERE type='table' AND name=?",
            (nome_tabella,),
        )
    return cur.fetchone() is not None


def main():
    print(airquality("pordenone"))
    

if __name__ == "__main__":
    main()