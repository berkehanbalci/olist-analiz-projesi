import os
import mysql.connector

# Olist veritabanına (MySQL) bağlantı oluşturan fonksiyon.
# Diğer analiz script'leri bu fonksiyonu import ederek kullanır.
def get_connection():
    
    # Sistemde 'DB_PASSWORD' adında bir ortam değişkeni arar.
    # Bulamazsa varsayılan olarak "1234" kullanır.
    # Böylece hem bu projede direkt çalışır, hem de başka biri kendi
    # şifresini koda dokunmadan ortam değişkeniyle tanımlayabilir.
    db_password = os.getenv("DB_PASSWORD", "1234")
    
    return mysql.connector.connect(
        host="localhost",      # MySQL sunucusu (yerel makine)
        user="root",           # MySQL kullanıcı adı
        password=db_password,  # MySQL şifresi
        database="olist_db"    # Kullanılacak veritabanı
    )

# Bu dosya direkt çalıştırıldığında bağlantıyı test eder
if __name__ == "__main__":
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM customers")
    result = cursor.fetchone()
    print(f"Customers tablosunda {result[0]} satır var.")
    conn.close()