-- Eğer varsa eski tabloları silelim (Temiz bir başlangıç için)
DROP TABLE IF EXISTS randevular;
DROP TABLE IF EXISTS kullanicilar;

-- 1. Kullanıcılar Tablosu (Kayıt ve Login için)
CREATE TABLE kullanicilar (
    id INT AUTO_INCREMENT PRIMARY KEY,
    tc_kimlik VARCHAR(11) NOT NULL UNIQUE,
    sifre VARCHAR(50) NOT NULL,
    ad VARCHAR(50),
    soyad VARCHAR(50),
    telefon VARCHAR(15)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 2. Randevular Tablosu (Randevu alma ve listeleme için)
CREATE TABLE randevular (
    id INT AUTO_INCREMENT PRIMARY KEY,
    tc_kimlik VARCHAR(11) NOT NULL,
    bolum VARCHAR(100) NOT NULL,
    doktor VARCHAR(100) NOT NULL,
    saat VARCHAR(10) NOT NULL,
    FOREIGN KEY (tc_kimlik) REFERENCES kullanicilar(tc_kimlik) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;