import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect("yorglass_uretim.db")
uretim = pd.read_sql_query("SELECT * FROM uretim_kayitlari", conn)
durus = pd.read_sql_query("SELECT * FROM durus_kayitlari", conn)
conn.close()

hat_ozet = (
    uretim.groupby("hat", as_index=False)
    .agg(
        toplam_hedef=("hedef_miktar", "sum"),
        toplam_uretim=("toplam_uretim", "sum"),
        toplam_fire=("fire_miktar", "sum"),
    )
)
hat_ozet["fire_orani_pct"] = (hat_ozet["toplam_fire"] / hat_ozet["toplam_uretim"]) * 100
hat_ozet["hedef_gerceklesme_pct"] = (hat_ozet["toplam_uretim"] / hat_ozet["toplam_hedef"]) * 100

durus_hat = durus.groupby("hat", as_index=False)["durus_dakika"].sum()
ozet = hat_ozet.merge(durus_hat, on="hat", how="left").fillna({"durus_dakika": 0})
ozet = ozet.sort_values("fire_orani_pct", ascending=False)

fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))
fig.patch.set_facecolor("white")

# --- DEĞİŞEN KISIM BURADA BAŞLIYOR (Sol panel: Fire Oranı %) ---
hat_sirasi = ["Temperleme", "Rodaj", "Kesim"]
ozet_fire = ozet.set_index("hat").reindex(hat_sirasi).reset_index()

renkler_fire = ["#C0392B" if h == "Temperleme" else "#5D6D7E" for h in ozet_fire["hat"]]
bars1 = axes[0].bar(ozet_fire["hat"], ozet_fire["fire_orani_pct"], color=renkler_fire, width=0.55)
axes[0].set_title("Hat Bazlı Fire Oranı (%)", fontsize=11, fontweight="bold", pad=10)
axes[0].set_ylabel("Fire Oranı (%)")
axes[0].set_ylim(0, max(ozet_fire["fire_orani_pct"].max() * 1.25, 1))
axes[0].grid(axis="y", linestyle="--", alpha=0.4)
axes[0].set_axisbelow(True)
axes[0].spines[["top", "right"]].set_visible(False)

for bar in bars1:
    y = bar.get_height()
    axes[0].text(
        bar.get_x() + bar.get_width() / 2,
        y + 0.2,
        f"%{y:.1f}",
        ha="center",
        va="bottom",
        fontsize=9,
        fontweight="bold",
    )
# --- DEĞİŞEN KISIM BURADA BİTİYOR ---

# Sağ panel: Toplam Duruş Süresi (Dakika)
ozet_durus = ozet.sort_values("durus_dakika", ascending=False)
renkler_durus = ["#D35400" if h == "Temperleme" else "#7F8C8D" for h in ozet_durus["hat"]]
bars2 = axes[1].bar(ozet_durus["hat"], ozet_durus["durus_dakika"], color=renkler_durus, width=0.55)
axes[1].set_title("30 Günlük Toplam Duruş (Dakika)", fontsize=11, fontweight="bold", pad=10)
axes[1].set_ylabel("Duruş Süresi (dk)")
axes[1].set_ylim(0, ozet_durus["durus_dakika"].max() * 1.25)
axes[1].grid(axis="y", linestyle="--", alpha=0.4)
axes[1].set_axisbelow(True)
axes[1].spines[["top", "right"]].set_visible(False)

for bar in bars2:
    y = bar.get_height()
    axes[1].text(bar.get_x() + bar.get_width() / 2, y + 40, f"{int(y)} dk", ha="center", va="bottom", fontsize=9, fontweight="bold")

fig.suptitle("Yorglass Üretim İzleme: Temperleme Hattı Öncelikli Kayıp Analizi", fontsize=13, fontweight="bold", y=1.02)
plt.tight_layout()
plt.savefig("yorglass_yonetici_grafigi.png", dpi=300, bbox_inches="tight")
plt.close()

en_riskli = ozet.iloc[0]
print("=== YÖNETİCİ ÖZETİ (SONUÇ -> GEREKÇE -> AKSİYON) ===")
print(f"1. Sonuç & Etki: En yüksek fire oranı %{en_riskli['fire_orani_pct']:.1f} ile {en_riskli['hat']} hattında; hedef gerçekleşme %{en_riskli['hedef_gerceklesme_pct']:.1f}.")
print(f"2. Gerekçe: {en_riskli['hat']} hattında toplam {int(en_riskli['durus_dakika'])} dk duruş ve Termal Şok ağırlıklı fire kaybı öne çıkıyor.")
print("3. Aksiyon: Gece vardiyası öncesinde fırın/ısı kalibrasyonu ve koruyucu bakım kontrol listesi uygulanmalı.")
print("Grafik kaydedildi: yorglass_yonetici_grafigi.png")