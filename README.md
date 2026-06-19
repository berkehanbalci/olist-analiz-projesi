# Olist E-Ticaret Satış Verisi Analizi

Bu proje, Kaggle'daki "Brazilian E-Commerce Public Dataset by Olist" veri setini kullanarak bir e-ticaret platformunun satış verilerini analiz eder. Veri MySQL veritabanına yüklenmiş, SQL sorguları ile analiz edilmiş ve Python (pandas, matplotlib, seaborn) ile görselleştirilmiştir.

Detaylı bulgular için [REPORT.md](REPORT.md) dosyasına bakınız.

## Proje Yapısı
```
olist-analiz-projesi/
├── sql/
│   ├── schema.sql       # Tablo oluşturma ve foreign key tanımları
│   ├── load_data.sql    # CSV verilerini veritabanına yükleme script'i
│   └── queries.sql      # Analiz sorguları (JOIN, GROUP BY, vb.)
├── python/
│   ├── db_connection.py        # MySQL bağlantı fonksiyonu
│   ├── analysis_monthly_sales.py  # Aylık sipariş/ciro grafikleri
│   └── analysis_other.py          # Kategori, eyalet, ödeme, review analizleri
├── outputs/              # Oluşturulan grafikler (.png)
├── REPORT.md             # Bulgular raporu
└── README.md
```
## Gereksinimler

- MySQL Server 8.0+ ve MySQL Workbench
- Python 3.10+
- Python kütüphaneleri: `pandas`, `mysql-connector-python`, `matplotlib`, `seaborn`

## Kurulum ve Çalıştırma

### 1. Veri Setini İndir

Kaggle'dan veri setini indirin: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

### 2. Veritabanını Oluştur

MySQL Workbench'te `CREATE DATABASE olist_db;` çalıştırın, ardından `sql/schema.sql` dosyasındaki tüm kodu çalıştırarak tabloları oluşturun.

### 3. Verileri Yükle

`sql/load_data.sql` dosyasındaki dosya yollarını (`C:/ProgramData/MySQL/MySQL Server 8.0/Uploads/...`) kendi sisteminizdeki CSV konumlarıyla güncelleyin, ardından script'i çalıştırın.

### 4. Python Ortamını Hazırla

```bash
cd python
python -m venv venv
.\venv\Scripts\Activate.ps1   # Windows
pip install pandas mysql-connector-python matplotlib seaborn
```

`db_connection.py` içindeki MySQL şifresini kendi root şifrenizle güncelleyin.

### 5. Analizleri Çalıştır

```bash
python analysis_monthly_sales.py
python analysis_other.py
```

Grafikler `outputs/` klasörüne kaydedilecektir.

## Süreç ve Yaklaşım

Proje şu sırayla geliştirilmiştir:

1. Veri seti incelendi, tablolar arası ilişkiler (foreign key'ler) belirlendi.
2. MySQL'de şema oluşturuldu ve CSV verileri `LOAD DATA INFILE` ile yüklendi.
3. Proje gereksinimlerindeki örnek sorular temel alınarak 5 analiz sorgusu yazıldı (aylık satış trendi, kategori bazlı satışlar, eyalet dağılımı, ödeme türleri, yorum-teslimat süresi ilişkisi).
4. Python ile veritabanına bağlanılarak sorgu sonuçları pandas DataFrame'e aktarıldı ve matplotlib/seaborn ile görselleştirildi.
5. Bulgular REPORT.md dosyasında özetlendi.

## Karşılaşılan Zorluklar

- **Büyük CSV dosyalarının yüklenmesi**: MySQL Workbench'in "Table Data Import Wizard" özelliği 99.000+ satırlık dosyalar için aşırı yavaş kaldı (satır satır INSERT). Bunun yerine `LOAD DATA INFILE` kullanılarak yükleme süresi saatlerden saniyelere indirildi.
- **CSV ayrıştırma hataları**: `order_reviews` tablosundaki yorum metinlerinde geçen özel karakterler (`\`) MySQL'in varsayılan kaçış karakteriyle çakıştığından `ESCAPED BY ''` ayarı kullanılarak çözüldü.
- **Python kurulum sorunu**: Sistemde MSYS2'ye ait bir Python yorumlayıcısı kurulu olduğu için pip paketleri (özellikle pandas/numpy) PyPI'dan wheel yerine kaynak koddan kurulmaya çalışıyor ve SSL sertifika hatası nedeniyle derleme başarısız oluyordu. Resmi python.org kurulumu ile çözüldü.

## Öğrenilenler

- Birden fazla tabloyu foreign key ilişkileriyle tasarlamak ve `JOIN` ile birleştirmek.
- Büyük veri setlerini verimli şekilde veritabanına aktarmak (`LOAD DATA INFILE`).
- `GROUP BY`, `DATE_FORMAT`, `DATEDIFF` gibi SQL fonksiyonlarıyla zaman bazlı ve istatistiksel analizler yapmak.
- Python'dan MySQL'e bağlanıp sorgu sonuçlarını pandas ile işlemek ve matplotlib/seaborn ile görselleştirmek.
- Git/GitHub ile düzenli commit geçmişi tutarak proje sürecini belgelemek.

## Kullanılan Araçların Rolü

- **SQL (MySQL)**: Verinin yapılandırılmış şekilde saklanması, tablolar arası ilişkilerin (foreign key) tanımlanması ve ham veriden anlamlı özet istatistiklerin (`JOIN`, `GROUP BY`, agregasyon fonksiyonları) üretilmesi için kullanıldı. Ağır hesaplama (gruplama, toplama) veritabanı seviyesinde yapılarak Python tarafına sadece özet veri aktarıldı.
- **Python**: SQL sorgu sonuçlarının pandas DataFrame'e aktarılması, ek işlenmesi ve matplotlib/seaborn ile görselleştirilmesi için kullanıldı.
- **GitHub**: Proje dosyalarının (kod, SQL script'leri, dokümantasyon, çıktı grafikleri) versiyon kontrolü ile düzenli ve takip edilebilir şekilde saklanması ve teslim edilmesi için kullanıldı.