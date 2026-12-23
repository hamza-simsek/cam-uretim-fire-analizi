# Cam Üretim Hatları: Fire ve Duruş Analizi (SQLite + Python)

> *Not: Bu çalışma, üretim verisi analitiği odağına paralel olarak tamamen sentetik veriyle hazırlanmış bağımsız bir portföy projesidir; herhangi bir kurumla resmi bağı veya gerçek operasyonel veri içermez.*

## Yönetici Özeti
- **Problem:** Üretim miktarındaki sapmaların, fire artışlarının ve hat duruşlarının kök nedenini tek görünümde toplamak.
- **Bulgu:** En yüksek fire oranı ve duruş yükü **Temperleme** hattında (özellikle gece vardiyasında **Termal Şok** ve mekanik arıza etkisiyle) yoğunlaşıyor.
- **Aksiyon:** Gece vardiyası öncesi ısı/kalibrasyon doğrulaması, koruyucu bakım planı ve vardiya bazlı fire kök neden alarmı.

## Çıktılar
- `veri_olustur.py`: 30 günlük ERP/MES tarzı üretim ve duruş verisi simülasyonu (yorglass_uretim.db).
- `analiz_sql.py`: Veri bütünlüğü kontrolü, LEFT JOIN duruş birleştirme, NULLIF güvenli oranlar ve OVER (PARTITION BY ...) kırılımları.
- `rapor_ve_grafik.py`: Yönetici grafiği ve konsol özeti.

![Yönetici Grafiği](yonetici_grafigi.png)
