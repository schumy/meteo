import sqlite3

def info(citta):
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

def main():
    ...

if __name__ == "__main__":
    main()