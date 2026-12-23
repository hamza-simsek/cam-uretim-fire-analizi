import sqlite3
import pandas as pd

conn = sqlite3.connect("yorglass_uretim.db")

hata_sorgusu = """
SELECT *
FROM uretim_kayitlari
WHERE fire_miktar > toplam_uretim
    OR fire_miktar < 0
    OR toplam_uretim <= 0
    OR hedef_miktar <= 0;
"""
hatalar = pd.read_sql_query(hata_sorgusu, conn)
print("--- 1. VERİ DOĞRULAMA (HATALI KAYIT SAYISI) ---")
print(len(hatalar))



hat_kpi_sorgusu = """
SELECT
    hat,
    COUNT(*) AS kayit_sayisi,
    SUM(hedef_miktar) AS toplam_hedef,
    SUM(toplam_uretim) AS toplam_uretim,
    SUM(fire_miktar) AS toplam_fire,
    ROUND(100.0 * SUM(fire_miktar) / NULLIF(SUM(toplam_uretim), 0), 2) AS fire_orani_pct,
    ROUND(100.0 * SUM(toplam_uretim) / NULLIF(SUM(hedef_miktar), 0), 2) AS hedef_gerceklesme_pct
FROM uretim_kayitlari
GROUP BY hat
ORDER BY fire_orani_pct DESC;
"""
print("\n--- 2. HAT BAZLI PERFORMANS ---")
print(pd.read_sql_query(hat_kpi_sorgusu, conn).to_string(index=False))



durus_sorgusu = """
SELECT
    u.hat,
    u.vardiya,
    ROUND(SUM(u.fire_miktar) * 1.0 / COUNT(DISTINCT u.tarih), 1) AS gunluk_ort_fire,
    COALESCE(SUM(d.durus_dakika), 0) AS toplam_durus_dk
FROM uretim_kayitlari u
LEFT JOIN durus_kayitlari d
    ON u.tarih = d.tarih
    AND u.hat = d.hat
    AND u.vardiya = d.vardiya
GROUP BY u.hat, u.vardiya
ORDER BY toplam_durus_dk DESC;
"""
print("\n--- 3. HAT VE VARDİYA BAZLI DURUŞ (DK) ---")
print(pd.read_sql_query(durus_sorgusu, conn).to_string(index=False))



neden_sorgusu = """
SELECT
    hat,
    fire_nedeni,
    SUM(fire_miktar) AS fire_adedi,
    ROUND(100.0 * SUM(fire_miktar) / SUM(SUM(fire_miktar)) OVER (PARTITION BY hat), 1) AS hat_ici_pay_pct
FROM uretim_kayitlari
GROUP BY hat, fire_nedeni
ORDER BY hat, fire_adedi DESC;
"""
print("\n--- 4. HAT İÇİ FİRE NEDENLERİ ---")
print(pd.read_sql_query(neden_sorgusu, conn).to_string(index=False))

conn.close()