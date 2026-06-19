"""
Bu script, Olist veri seti üzerinde 4 farklı analiz yapar ve her biri için
bir grafik üretip outputs/ klasörüne kaydeder:
  1. En çok satan ürün kategorileri (bar grafik)
  2. Eyaletlere göre satış dağılımı (bar grafik)
  3. Ödeme türlerinin dağılımı (pasta grafik)
  4. Yorum puanı - teslimat süresi ilişkisi (bar grafik)
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from db_connection import get_connection

# Bu kod dosyasının konumunu (python klasörünü) dinamik olarak bulur
current_dir = os.path.dirname(os.path.abspath(__file__))

conn = get_connection()

# --- 1. En çok satan kategoriler ---
# Ürün kategorilerini, kategori-ürün ve ürün-kategori_çevirisi tabloları
# ile birleştirip toplam satış tutarına göre en yüksek 10 kategoriyi bulur.
query_kategori = """
SELECT 
    pt.product_category_name_english AS kategori,
    COUNT(oi.order_item_id) AS satis_adedi,
    ROUND(SUM(oi.price), 2) AS toplam_satis
FROM order_items oi
JOIN products p ON oi.product_id = p.product_id
JOIN product_category_name_translation pt ON p.product_category_name = pt.product_category_name
GROUP BY kategori
ORDER BY toplam_satis DESC
LIMIT 10;
"""
df_kategori = pd.read_sql(query_kategori, conn)

plt.figure(figsize=(10, 6))
sns.barplot(data=df_kategori, x='toplam_satis', y='kategori', palette='viridis')
plt.title('En Çok Satış Yapan 10 Ürün Kategorisi')
plt.xlabel('Toplam Satış (R$)')
plt.ylabel('Kategori')
plt.tight_layout()

# Evrensel grafik kaydetme yolu
plt.savefig(os.path.join(current_dir, "..", "outputs", "top_kategoriler.png"))
plt.close()


# --- 2. Eyaletlere göre satış dağılımı ---
# Siparişleri müşteri eyaletine göre gruplayıp en yüksek ciroya sahip
# 10 eyaleti bulur (iptal edilen siparişler hariç).
query_eyalet = """
SELECT 
    c.customer_state AS eyalet,
    COUNT(DISTINCT o.order_id) AS siparis_sayisi,
    ROUND(SUM(oi.price + oi.freight_value), 2) AS toplam_ciro
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
WHERE o.order_status != 'canceled'
GROUP BY eyalet
ORDER BY toplam_ciro DESC
LIMIT 10;
"""
df_eyalet = pd.read_sql(query_eyalet, conn)

plt.figure(figsize=(10, 6))
sns.barplot(data=df_eyalet, x='eyalet', y='toplam_ciro', palette='magma')
plt.title('En Yüksek Ciroya Sahip 10 Eyalet')
plt.xlabel('Eyalet')
plt.ylabel('Toplam Ciro (R$)')
plt.tight_layout()

# Evrensel grafik kaydetme yolu
plt.savefig(os.path.join(current_dir, "..", "outputs", "top_eyaletler.png"))
plt.close()


# --- 3. Ödeme türleri ---
# Tüm ödemelerin, ödeme türüne göre kullanım sayısını hesaplar.
query_odeme = """
SELECT 
    payment_type AS odeme_turu,
    COUNT(*) AS kullanim_sayisi
FROM order_payments
GROUP BY odeme_turu
ORDER BY kullanim_sayisi DESC;
"""
df_odeme = pd.read_sql(query_odeme, conn)

plt.figure(figsize=(8, 8))
plt.pie(df_odeme['kullanim_sayisi'], labels=df_odeme['odeme_turu'], autopct='%1.1f%%', startangle=90)
plt.title('Ödeme Türlerinin Dağılımı')
plt.tight_layout()

# Evrensel grafik kaydetme yolu
plt.savefig(os.path.join(current_dir, "..", "outputs", "odeme_turleri.png"))
plt.close()


# --- 4. Yorum puanı vs teslimat süresi ---
# Her yorum puanı (1-5) için, teslim edilmiş siparişlerin ortalama
# teslimat süresini (sipariş tarihi - teslim tarihi farkı) hesaplar.
query_review = """
SELECT 
    r.review_score,
    ROUND(AVG(DATEDIFF(o.order_delivered_customer_date, o.order_purchase_timestamp)), 1) AS ort_teslimat_suresi_gun
FROM order_reviews r
JOIN orders o ON r.order_id = o.order_id
WHERE o.order_delivered_customer_date IS NOT NULL
GROUP BY r.review_score
ORDER BY r.review_score;
"""
df_review = pd.read_sql(query_review, conn)

plt.figure(figsize=(8, 5))
sns.barplot(data=df_review, x='review_score', y='ort_teslimat_suresi_gun', palette='coolwarm')
plt.title('Yorum Puanına Göre Ortalama Teslimat Süresi')
plt.xlabel('Yorum Puanı (1-5)')
plt.ylabel('Ortalama Teslimat Süresi (Gün)')
plt.tight_layout()

# Evrensel grafik kaydetme yolu
plt.savefig(os.path.join(current_dir, "..", "outputs", "review_vs_teslimat.png"))
plt.close()

conn.close()
print("Tüm grafikler oluşturuldu!")
print("\n--- Kategoriler ---\n", df_kategori)
print("\n--- Eyaletler ---\n", df_eyalet)
print("\n--- Ödeme Türleri ---\n", df_odeme)
print("\n--- Review vs Teslimat ---\n", df_review)