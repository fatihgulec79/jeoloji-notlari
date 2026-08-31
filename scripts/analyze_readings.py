#!/usr/bin/env python3
"""
Basit örnek: data/sample_readings.csv dosyasını okuyup özet istatistikleri yazdırır.
"""
import csv
from collections import Counter

def read_data(path):
    with open(path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        return list(reader)

def summarize(records):
    elevations = [float(r['elevation_m']) for r in records]
    rocks = Counter(r['rock_type'] for r in records)
    print(f"Kayıt sayısı: {len(records)}")
    print(f"Minimum yükseklik: {min(elevations)} m")
    print(f"Maksimum yükseklik: {max(elevations)} m")
    print("Kaya türleri:")
    for rock, count in rocks.items():
        print(f" - {rock}: {count}")

if __name__ == '__main__':
    records = read_data('data/sample_readings.csv')
    summarize(records)
