import sqlite3
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

np.random.seed(42)

baslangic = datetime(2026, 11, 1)
gun_sayisi = 30
hatlar = ["Kesim", "Rodaj", "Temperleme"]
vardiyalar = ["Sabah", "Aksam", "Gece"]
fire_nedenleri = ["Kırılma", "Çizik", "Termal Şok", "Ölçü Hatası"]
durus_nedenleri = ["Mekanik Arıza", "Kalıp Değişimi", "Hammadde Bekleme", "Planlı Bakım"]

uretim_satirlari = []
durus_satirlari = []

for gun in range(gun_sayisi):
    tarih = (baslangic + timedelta(days=gun)).strftime("%Y-%m-%d")
    for hat in hatlar:
        for vardiya in vardiyalar:
            hedef = 1000

            if hat == "Temperleme":
                temel_fire_orani = np.random.uniform(0.06, 0.11)
            else:
                temel_fire_orani = np.random.uniform(0.015, 0.035)

            if vardiya == "Gece":
                temel_fire_orani += 0.02

            uretim = int(np.random.normal(loc=950, scale=40))
            fire = int(uretim * temel_fire_orani)
            saglam_uretim = uretim - fire

            if hat == "Temperleme":
                neden = np.random.choice(fire_nedenleri, p=[0.2, 0.1, 0.6, 0.1])
            else:
                neden = np.random.choice(fire_nedenleri, p=[0.4, 0.35, 0.05, 0.2])

            uretim_satirlari.append({
                "tarih": tarih,
                "hat": hat,
                "vardiya": vardiya,
                "hedef_miktar": hedef,
                "toplam_uretim": uretim,
                "saglam_uretim": saglam_uretim,
                "fire_miktar": fire,
                "fire_nedeni": neden
            })

            if np.random.rand() < (0.45 if hat == "Temperleme" else 0.20):
                durus_dk = int(np.random.uniform(20, 95))
                d_neden = np.random.choice(
                    durus_nedenleri,
                    p=[0.5, 0.2, 0.15, 0.15] if hat == "Temperleme" else [0.2, 0.4, 0.2, 0.2]
                )
                durus_satirlari.append({
                    "tarih": tarih,
                    "hat": hat,
                    "vardiya": vardiya,
                    "durus_dakika": durus_dk,
                    "durus_nedeni": d_neden
                })


conn = sqlite3.connect("yorglass_uretim.db")
pd.DataFrame(uretim_satirlari).to_sql("uretim_kayitlari", conn, if_exists="replace", index=False)
pd.DataFrame(durus_satirlari).to_sql("durus_kayitlari", conn, if_exists="replace", index=False)
conn.close()

print(f"Tamamlandı! {len(uretim_satirlari)} üretim kaydı ve {len(durus_satirlari)} duruş kaydı 'yorglass_uretim.db' içine yazıldı.")