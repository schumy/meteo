# Meteo e qualità dell'aria: confronto tra due città

Programma da terminale in Python che scarica dati meteo e di qualità dell'aria di due città italiane, li salva in database SQLite e li confronta con un riepilogo testuale e con dei grafici.

![Esempio di grafici](immagini/grafici.png)
![Esempio output testuale](immagini/op_testuale.png)

## Cosa fa

1. Chiede i nomi di due città italiane e ne ricava le coordinate.
2. Scarica gli ultimi 30 giorni di dati orari (temperatura, umidità, precipitazioni, vento, PM10 e PM2.5).
3. Salva tutto in un database SQLite per ogni città (`data/<città>.db`). Se i dati esistono già, chiede se aggiornarli.
4. Stampa nel terminale un riepilogo per città (minimo, media e massimo di temperatura, umidità e precipitazioni, più il totale delle precipitazioni).
5. Mostra due grafici a barre affiancati: massimo giornaliero della velocità del vento e del PM10, per i soli giorni in cui sono disponibili i dati di entrambe le città.

## Tecnologie

- Python
- SQLite (modulo `sqlite3`)
- pandas, NumPy, Matplotlib
- requests, per le API di [Open-Meteo](https://open-meteo.com/) (previsioni/storico, qualità dell'aria, geocoding)

## Installazione

```bash
git clone https://github.com/schumy/meteo
cd meteo

python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux / macOS
source .venv/bin/activate

pip install -r requirements.txt
```

Testato con Python 3.14.

## Utilizzo

```bash
python main.py
```

Il programma chiede le due città:

```
Che città vuoi confrontare?
Città A: trieste
Città B: pordenone
```

La prima volta scarica i dati. Dalle volte successive, se il database della città esiste già, chiede se vuoi aggiornarlo (`y`/`n`).
La cartella `data/` viene creata automaticamente.

## Struttura del progetto

```
meteo/
├── main.py            # flusso principale: input, download, riepilogo, grafici
├── requirements.txt
├── immagini           # screenshot per README
├── data/              # database SQLite (uno per città, non tracciati da git)
└── src/
    ├── coordinate.py  # coordinate di una città (geocoding Open-Meteo)
    ├── extract.py     # download dei dati dalle API
    ├── transform.py   # trasformazione dei dati in liste di dizionari
    ├── load.py        # scrittura nel database SQLite
    ├── utils.py       # query SQL di lettura e riepiloghi
    └── charts.py      # grafici a barre
```

Il progetto segue lo schema **extract → transform → load**: `extract.py` scarica, `transform.py` prepara i dati, `load.py` li salva, e `utils.py` li rilegge con query SQL.

## Database

Ogni file `.db` contiene due tabelle con una riga per ogni ora:

| Tabella | Colonne |
|---------|---------|
| `meteo` | `Ora`, `Temperatura`, `Umidita`, `Precipitazioni`, `Vento` |
| `pm`    | `Ora`, `Pm10`, `Pm2_5` |

I valori giornalieri mostrati nei grafici si ottengono con query di aggregazione (`GROUP BY date(Ora)` e `MAX`).

## Note sui dati

- I dati provengono da modelli e rianalisi di Open-Meteo, non da misurazioni di centraline locali.
- Le ore sono nel fuso orario locale della città.
- Le città sono cercate con il geocoding di Open-Meteo limitandosi all'Italia.
- Le città vanno scritte con il nome esatto.
- Mancano umidità e temperatura totali perchè il dato, in questo caso, non ha rilevanza.

## Possibili sviluppi

- Gestione degli errori migliore (database corrotti, risposte api incomplete...).
- Scelta del numero di giorni da confrontare (le API arrivano a circa 90).
- Test automatici con pytest.
- Grafici per altre grandezze (temperatura, umidità, PM2.5).
