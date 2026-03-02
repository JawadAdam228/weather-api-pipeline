import requests
import json
import sys
import csv

# KOORDINATEN & WETTER
api_key = '[API KEY]'
stadt = 'Los Angeles'
geo_url = f"http://api.openweathermap.org/geo/1.0/direct?q={stadt}&limit=1&appid={api_key}"
geo_res = requests.get(geo_url)
try:
    geo_res.raise_for_status()
except Exception as exc:
    print(f"folgender Fehler is aufgetreten: {exc}")
    sys.exit()
geo_data = geo_res.json()

lat = geo_data[0]['lat']
lon = geo_data[0]['lon']

print(f"Gefundende Kordinaten für {stadt}: Lat={lat}, Lon={lon}")
print("-" * 30)

wetter_url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&units=metric&lang=de&appid={api_key}"
wetter_res = requests.get(wetter_url)
try:
    wetter_res.raise_for_status()
except Exception as exc:
    print(f"folgender Fehler is aufgetreten: {exc}")
    sys.exit()
wetter_data = wetter_res.json()
temperatur = wetter_data['main']['temp']
beschreibung = wetter_data['weather'][0]['description']

print(f"aktuelles Wetter in {stadt}:")
print(f"Temperatur: {temperatur}°C")
print(f"Beschreibung: {beschreibung}")


print("Speiche das Wetter in eine CSV-Datei...")

with open('wetter_daten.csv', 'w', newline="", encoding='utf-8-sig') as datei:
    schreiber = csv.writer(datei, delimiter=";")
    schreiber.writerow(['Stadt', 'Temperatur (°C)', 'Wetterlage'])
    schreiber.writerow([stadt, temperatur, beschreibung])

print("Wetter gespeichert!")
