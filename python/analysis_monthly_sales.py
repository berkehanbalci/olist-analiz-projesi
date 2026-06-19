"""
Bu script, aylara göre toplam sipariş sayısı ve toplam ciroyu hesaplar
ve iki ayrı çizgi grafik olarak outputs/ klasörüne kaydeder.
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
from db_connection import get_connection

# Veritabanına bağlan
conn = get_connection()

# Aylık sipariş sayısı ve ciroyu hesaplayan SQL sorgusu
# (iptal edilen siparişler hariç tutulur)
query = """
SELECT 
    DATE_FORMAT(o.order_purchase_timestamp, '%Y-%m') AS ay,
    COUNT(DISTINCT o.order_id) AS siparis_sayisi,
    ROUND(SUM(oi.price + oi.freight_value), 2) AS toplam_ciro
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
WHERE o.order_status != 'canceled'
GROUP BY ay
ORDER BY ay;
"""

# Sorgu sonucunu pandas DataFrame'e aktar
df = pd.read_sql(query, conn)
conn.close()

print(df)

# Grafiklerin kaydedileceği outputs/ klasörünün tam yolu
# (script'in nerede çalıştırıldığına bakılmaksızın doğru çalışması için)
current_dir = os.path.dirname(os.path.abspath(__file__))

# --- Grafik 1: Aylık Sipariş Sayısı (çizgi grafik) ---
plt.figure(figsize=(12, 5))
plt.plot(df['ay'], df['siparis_sayisi'], marker='o')
plt.xticks(rotation=45)
plt.title('Aylara Göre Sipariş Sayısı')
plt.xlabel('Ay')
plt.ylabel('Sipariş Sayısı')
plt.tight_layout()
plt.savefig(os.path.join(current_dir, "..", "outputs", "aylik_siparis_sayisi.png"))
plt.close()

# --- Grafik 2: Aylık Toplam Ciro (çizgi grafik) ---
plt.figure(figsize=(12, 5))
plt.plot(df['ay'], df['toplam_ciro'], marker='o', color='green')
plt.xticks(rotation=45)
plt.title('Aylara Göre Toplam Ciro (R$)')
plt.xlabel('Ay')
plt.ylabel('Ciro (R$)')
plt.tight_layout()
plt.savefig(os.path.join(current_dir, "..", "outputs", "aylik_ciro.png"))
plt.close()

print("Grafikler outputs klasörüne kaydedildi!")