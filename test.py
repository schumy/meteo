import sqlite3
from pathlib import Path

# Adatta il percorso al tuo file .db reale
DB_PATH = Path("data/meteo.db")


def main() -> None:
    if not DB_PATH.exists():
        raise FileNotFoundError(f"Database non trovato: {DB_PATH.resolve()}")

    uri = f"{DB_PATH.resolve().as_uri()}?mode=ro"
    conn = sqlite3.connect(uri, uri=True)
    cur = conn.cursor()

    # 1. Conteggio e intervallo temporale
    tot, prima, ultima = cur.execute("""
        SELECT COUNT(*), MIN(Ora), MAX(Ora)
        FROM meteo_30_giorni
    """).fetchone()
    print(f"Righe: {tot} | Da: {prima} | A: {ultima}")

    # 2. Valori NULL per colonna
    temp_null, umid_null, pioggia_null = cur.execute("""
        SELECT
            SUM(CASE WHEN temperatura IS NULL THEN 1 ELSE 0 END),
            SUM(CASE WHEN umidita IS NULL THEN 1 ELSE 0 END),
            SUM(CASE WHEN precipitazioni IS NULL THEN 1 ELSE 0 END)
        FROM meteo_30_giorni
    """).fetchone()
    print(f"NULL -> temp: {temp_null}, umidita: {umid_null}, precipitazioni: {pioggia_null}")

    # 3. Duplicati su data (utile per controllare se hai dati orari o giornalieri)
    duplicati = cur.execute("""
        SELECT Ora, COUNT(*) AS n
        FROM meteo_30_giorni
        GROUP BY Ora
        HAVING COUNT(*) > 1
    """).fetchall()
    print(f"Date duplicate: {len(duplicati)}")

    # 4. Controllo range fisici
    min_t, max_t, min_h, max_h, pioggia_tot = cur.execute("""
        SELECT
            MIN(temperatura),
            MAX(temperatura),
            MIN(umidita),
            MAX(umidita),
            SUM(precipitazioni)
        FROM meteo_30_giorni
    """).fetchone()
    print(
        f"Range -> temp [{min_t} .. {max_t}] °C, "
        f"umidita [{min_h} .. {max_h}] %, "
        f"pioggia tot: {pioggia_tot}"
    )

    # 5. Ultime 5 righe
    ultime = cur.execute("""
        SELECT Ora, temperatura, umidita, precipitazioni
        FROM meteo_30_giorni
        ORDER BY Ora DESC
        LIMIT 5
    """).fetchall()
    print("Ultime 5 righe:", ultime)

    conn.close()


if __name__ == "__main__":
    main()