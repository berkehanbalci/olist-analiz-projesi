# Olist E-Ticaret Satış Verisi Analizi - Bulgular Raporu

## 1. Genel Bakış

Bu raporda, Brezilyalı e-ticaret platformu Olist'in 2016-2018 yılları arasındaki 
sipariş verileri analiz edilmiştir. Veri seti 99.441 sipariş, 32.951 ürün, 
3.095 satıcı ve 99.224 müşteri yorumu içermektedir.

## 2. Aylık Sipariş ve Ciro Trendi

![Aylık Sipariş Sayısı](outputs/aylik_siparis_sayisi.png)
![Aylık Ciro](outputs/aylik_ciro.png)

- Platform 2016-09'da çok düşük hacimle başlamış, 2017 boyunca istikrarlı bir 
  büyüme göstermiştir.
- 2017-11'de büyük bir sıçrama görülmektedir (7.421 sipariş, ~1.17M R$ ciro) — 
  bu ay Black Friday dönemine denk gelmektedir.
- 2018 başından itibaren satışlar aylık 6.000-7.000 sipariş bandında 
  istikrar kazanmıştır.
- 2018-09 verisi sadece 1 sipariş içermektedir; bu, veri setinin o tarihte 
  kesildiğini göstermektedir.

## 3. En Çok Satan Ürün Kategorileri

![Top Kategoriler](outputs/top_kategoriler.png)

En yüksek ciroya sahip kategoriler:
1. **health_beauty** - 1.258.681 R$ (9.670 satış)
2. **watches_gifts** - 1.205.005 R$ (5.991 satış)
3. **bed_bath_table** - 1.036.988 R$ (11.115 satış)
4. **sports_leisure** - 988.048 R$
5. **computers_accessories** - 911.954 R$

`watches_gifts` kategorisi, daha az satış adedine rağmen yüksek ciro 
üretmektedir — bu, kategorideki ürünlerin birim fiyatının yüksek olduğunu 
göstermektedir.

## 4. Eyaletlere Göre Satış Dağılımı

![Top Eyaletler](outputs/top_eyaletler.png)

Satışlar coğrafi olarak büyük ölçüde **São Paulo (SP)** eyaletinde 
yoğunlaşmıştır. Bunu Rio de Janeiro (RJ) ve Minas Gerais (MG) takip 
etmektedir. Bu üç eyalet, toplam cironun büyük bir kısmını oluşturmaktadır 
ve Brezilya'nın güneydoğu bölgesindeki ekonomik yoğunluğu yansıtmaktadır.

## 5. Ödeme Türlerinin Dağılımı

![Ödeme Türleri](outputs/odeme_turleri.png)

| Ödeme Türü   | Kullanım Sayısı | Yüzde |
|--------------|-----------------|-------|
| Kredi Kartı  | 76.795          | %73.9 |
| Boleto       | 19.784          | %19.0 |
| Voucher      | 5.775           | %5.6  |
| Banka Kartı  | 1.529           | %1.5  |

Kredi kartı, müşterilerin tercih ettiği ödeme yöntemi olup işlemlerin 
yaklaşık dörtte üçünü oluşturmaktadır. Boleto (Brezilya'ya özgü banka 
havalesi sistemi), ikinci en popüler yöntemdir.

## 6. Yorum Puanı ve Teslimat Süresi İlişkisi

![Review vs Teslimat](outputs/review_vs_teslimat.png)

| Yorum Puanı | Ortalama Teslimat Süresi (Gün) |
|-------------|--------------------------------|
| 1 ⭐        | 21.3                           |
| 2 ⭐⭐       | 16.6                           |
| 3 ⭐⭐⭐      | 14.2                           |
| 4 ⭐⭐⭐⭐     | 12.3                           |
| 5 ⭐⭐⭐⭐⭐    | 10.6                           |

Bu, projenin **en güçlü bulgusudur**: Teslimat süresi ile müşteri memnuniyeti 
arasında net ve doğrusal bir ters ilişki vardır. 1 yıldız alan siparişlerin 
ortalama teslimat süresi (21.3 gün), 5 yıldız alan siparişlere göre 
(10.6 gün) **iki kattan fazladır**. Bu sonuç, Olist'in lojistik süreçlerini 
iyileştirmesinin doğrudan müşteri memnuniyetine yansıyacağını göstermektedir.

## 7. Sonuç

Analiz, Olist platformunun 2017 yılında güçlü bir büyüme yaşadığını, 
satışların belirli kategorilerde (sağlık/güzellik, ev eşyaları) ve 
coğrafi olarak güneydoğu bölgesinde yoğunlaştığını ortaya koymaktadır. 
En kritik operasyonel bulgu, teslimat sürelerinin müşteri memnuniyeti 
üzerindeki doğrudan etkisidir; bu alan iyileştirmeye en açık ve en yüksek 
etkili alandır.