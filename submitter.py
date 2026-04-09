import csv
import requests
import time

URL = 'https://docs.google.com/forms/d/e/IDE_A_TE_FORM_ID-D/formResponse'

# Itt kell összekötni a CSV oszlopait a Google Form ID-kkal
MAPPING = {
    'szerepkor': 'entry.111111111',
    'hazi_feladat': 'entry.222222222',
    'iskolai_legkor': 'entry.333333333'
}

def bekuldes():
    with open('valaszok.csv', mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for i, row in enumerate(reader):
            # Adatcsomag összeállítása
            payload = {MAPPING[key]: value for key, value in row.items()}
            
            try:
                res = requests.post(URL, data=payload)
                if res.status_code == 200:
                    print(f"{i+1}. sor sikeresen beküldve.")
                else:
                    print(f"Hiba a {i+1}. sornál: {res.status_code}")
            except Exception as e:
                print(f"Hiba történt: {e}")
            
            # Késleltetés a tiltás elkerülésére
            time.sleep(1)

bekuldes()