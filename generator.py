import csv
import random

# Beállítások
FILENAME = 'valaszok.csv'
KITOLTESEK_SZAMA = 100

def general_adatokat():
    with open(FILENAME, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        # Fejléc: Szerepkör, Kérdés1, Kérdés2, stb.
        writer.writerow(['szerepkor', 'hazi_feladat', 'iskolai_legkor'])

        for _ in range(KITOLTESEK_SZAMA):
            szerep = random.choices(['Diák', 'Szülő', 'Tanár'], weights=[60, 30, 10])[0]
            
            # Kérdés 1: Házi feladat mennyisége
            if szerep == 'Diák':
                q1 = random.choices(['Kevés', 'Megfelelő', 'Sok'], weights=[5, 15, 80])[0]
                q2 = random.choices(['Szuper', 'Oké', 'Rossz'], weights=[40, 50, 10])[0]
            elif szerep == 'Szülő':
                q1 = random.choices(['Kevés', 'Megfelelő', 'Sok'], weights=[20, 70, 10])[0]
                q2 = random.choices(['Szuper', 'Oké', 'Rossz'], weights=[30, 60, 10])[0]
            else: # Tanár
                q1 = random.choices(['Kevés', 'Megfelelő', 'Sok'], weights=[60, 35, 5])[0]
                q2 = random.choices(['Szuper', 'Oké', 'Rossz'], weights=[70, 25, 5])[0]

            writer.writerow([szerep, q1, q2])

print(f"{FILENAME} generálása kész.")
general_adatokat()