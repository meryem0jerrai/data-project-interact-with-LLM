import re
from datetime import datetime

path = r"C:\Users\merye\Desktop\datalarger.txt"
sentences = []

with open(path, 'r', encoding='utf-8') as f: 
    f.seek(0)
    for line in f:
         #extraction des données stesps, start and end
         value_match = re.search(r'value="(\d+)"', line)
         startDate_match = re.search(r'startDate="([^"]+)"', line)
         endDate_match = re.search(r'endDate="([^"]+)"', line)
        
         #extraction de période marche: à faire 
         date_format = "%Y-%m-%d %H:%M:%S %z"
         start_dt = datetime.strptime(startDate_match.group(1), date_format)
         end_dt = datetime.strptime(endDate_match.group(1), date_format)
         diff = end_dt - start_dt
         minutes = diff.total_seconds() / 60
         #Le {startDate_match.group(1)[:10]} a
         sentence = f"Le {startDate_match.group(1)[:10]} a {startDate_match.group(1)[11:19]}, Meryem a fait {value_match.group(1)} pas pendant {round(minutes, 2)} minutes. "
         sentences.append(sentence)

with open("forapi.txt", "w") as fichier: # gère close() automatiquement
    # traitement
    for car in sentences:
        fichier.write(car)
        fichier.write("\n")
