-- ============================================
-- ANALIZ SORGULARI
-- ============================================

-- 1. Aylara göre toplam sipariş ve ciro
SELECT 
    DATE_FORMAT(o.order_purchase_timestamp, '%Y-%m') AS ay,
    COUNT(DISTINCT o.order_id) AS siparis_sayisi,
    ROUND(SUM(oi.price + oi.freight_value), 2) AS toplam_ciro
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
WHERE o.order_status != 'canceled'
GROUP BY ay
ORDER BY ay;


-- 2. En çok satan ürün kategorileri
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


-- 3. Eyaletlere göre satış dağılımı
SELECT 
    c.customer_state AS eyalet,
    COUNT(DISTINCT o.order_id) AS siparis_sayisi,
    ROUND(SUM(oi.price + oi.freight_value), 2) AS toplam_ciro
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
WHERE o.order_status != 'canceled'
GROUP BY eyalet
ORDER BY toplam_ciro DESC;


-- 4. Ödeme türlerinin kullanım oranları
SELECT 
    payment_type AS odeme_turu,
    COUNT(*) AS kullanim_sayisi,
    ROUND(SUM(payment_value), 2) AS toplam_tutar,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM order_payments), 2) AS yuzde
FROM order_payments
GROUP BY odeme_turu
ORDER BY kullanim_sayisi DESC;


-- 5. Müşteri yorum puanlarının teslimat süresiyle ilişkisi
SELECT 
    r.review_score,
    COUNT(*) AS yorum_sayisi,
    ROUND(AVG(DATEDIFF(o.order_delivered_customer_date, o.order_purchase_timestamp)), 1) AS ort_teslimat_suresi_gun
FROM order_reviews r
JOIN orders o ON r.order_id = o.order_id
WHERE o.order_delivered_customer_date IS NOT NULL
GROUP BY r.review_score
ORDER BY r.review_score;