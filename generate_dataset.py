import csv
import random
from datetime import datetime, timedelta

random.seed(7)

locations = [
    {"location": "Bundaran HI", "base": 60, "lat": -6.195, "lon": 106.823},
    {"location": "Kelapa Gading", "base": 55, "lat": -6.158, "lon": 106.905},
    {"location": "Jagakarsa", "base": 50, "lat": -6.334, "lon": 106.821},
    {"location": "Lubang Buaya", "base": 58, "lat": -6.290, "lon": 106.900},
    {"location": "Kebon Jeruk", "base": 57, "lat": -6.200, "lon": 106.760},
    {"location": "Cempaka Putih", "base": 52, "lat": -6.190, "lon": 106.850},
    {"location": "Pancoran", "base": 54, "lat": -6.275, "lon": 106.845},
    {"location": "Setiabudi", "base": 51, "lat": -6.220, "lon": 106.820},
    {"location": "Tebet", "base": 53, "lat": -6.230, "lon": 106.840},
    {"location": "Senayan", "base": 49, "lat": -6.225, "lon": 106.800},
    {"location": "Pluit", "base": 48, "lat": -6.130, "lon": 106.790},
    {"location": "Mangga Dua", "base": 55, "lat": -6.140, "lon": 106.830},
    {"location": "Cilandak", "base": 50, "lat": -6.285, "lon": 106.800},
    {"location": "Tanah Abang", "base": 57, "lat": -6.180, "lon": 106.820},
    {"location": "Kuningan", "base": 52, "lat": -6.210, "lon": 106.830},
]

def get_status(pm25):
    if pm25 <= 15:
        return "Baik"
    if pm25 <= 35:
        return "Sedang"
    if pm25 <= 75:
        return "Tidak Sehat"
    return "Berbahaya"

start_date = datetime(2026, 5, 1)
rows = []

for day in range(60):
    current_date = start_date + timedelta(days=day)

    for loc in locations:
        variation = random.uniform(-8, 8)
        temp = random.uniform(27, 34)
        humidity = random.uniform(65, 95)

        pm25 = max(5, loc["base"] + variation)

        rows.append({
            "date": current_date.strftime("%Y-%m-%d"),
            "location": loc["location"],
            "pm25": round(pm25, 2),
            "temperature": round(temp, 1),
            "humidity": round(humidity, 1),
            "latitude": loc["lat"],
            "longitude": loc["lon"],
            "status": get_status(pm25)
        })

fieldnames = [
    "date",
    "location",
    "pm25",
    "temperature",
    "humidity",
    "latitude",
    "longitude",
    "status"
]

with open("dataset/raw_data.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

with open("dataset/clean_data.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

print("Dataset berhasil dibuat.")
print("Total data:", len(rows))
print("File: dataset/raw_data.csv")
print("File: dataset/clean_data.csv")