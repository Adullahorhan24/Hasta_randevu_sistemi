import mysql.connector
from mysql.connector import Error

def test_database_connection():
    try:
        # Veritabanı bağlantısını test et
        connection = mysql.connector.connect(
            host='localhost',
            user='root',
            password='Apoorhan09.'
        )
        
        if connection.is_connected():
            print("MySQL sunucusuna bağlantı başarılı!")
            
            # Veritabanını kontrol et
            cursor = connection.cursor()
            cursor.execute("SHOW DATABASES LIKE 'hastane_randevu'")
            result = cursor.fetchone()
            
            if result:
                print("'hastane_randevu' veritabanı mevcut.")
                
                # Tabloları kontrol et
                cursor.execute("USE hastane_randevu")
                cursor.execute("SHOW TABLES")
                tables = cursor.fetchall()
                
                if tables:
                    print("\nMevcut tablolar:")
                    for table in tables:
                        print(f"- {table[0]}")
                else:
                    print("\nVeritabanında tablo bulunamadı!")
            else:
                print("'hastane_randevu' veritabanı bulunamadı!")
                print("\nVeritabanını oluşturmak için setup_database.sql dosyasını çalıştırın.")
            
            cursor.close()
            connection.close()
            print("\nVeritabanı bağlantısı kapatıldı.")
            
    except Error as e:
        print(f"\nHATA: {e}")
        print("\nÇözüm önerileri:")
        print("1. MySQL sunucusunun yüklü ve çalışır durumda olduğundan emin olun")
        print("2. MySQL sunucusunun 'localhost' adresinde çalıştığından emin olun")
        print("3. Root kullanıcısının şifresinin boş olduğundan emin olun")
        print("4. MySQL sunucusunu yeniden başlatmayı deneyin")

if __name__ == "__main__":
    test_database_connection() 