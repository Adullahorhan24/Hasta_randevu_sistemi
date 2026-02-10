from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import QLineEdit, QMessageBox, QMainWindow
import mysql.connector
from mysql.connector import Error
import sys
import os

class KayitWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        
    def setupUi(self, Form):
        self.setWindowTitle("Kayıt Ol")
        self.setFixedSize(424, 412)
        self.setStyleSheet("background-color: rgb(170, 255, 255);")
        
        # Başlık
        self.label = QtWidgets.QLabel(self)
        self.label.setGeometry(QtCore.QRect(110, 20, 201, 31))
        self.label.setStyleSheet("font: 75 10pt \"MS Shell Dlg 2\"; color: rgb(170, 0, 0);")
        self.label.setText("KAYIT OLMA EKRANI")
        
        # TC Kimlik
        self.label_tc = QtWidgets.QLabel(self)
        self.label_tc.setGeometry(QtCore.QRect(40, 80, 131, 21))
        self.label_tc.setStyleSheet("background-color: rgb(219, 255, 255); font: 75 8pt \"MS Shell Dlg 2\";")
        self.label_tc.setText("TC KİMLİK NUMARASI")
        
        self.tc_kimlik_line = QtWidgets.QLineEdit(self)
        self.tc_kimlik_line.setGeometry(QtCore.QRect(170, 80, 141, 22))
        self.tc_kimlik_line.setStyleSheet("background-color: rgb(207, 255, 250); font: 75 8pt \"MS Shell Dlg 2\";")
        
        # Şifre
        self.label_sifre = QtWidgets.QLabel(self)
        self.label_sifre.setGeometry(QtCore.QRect(40, 120, 131, 21))
        self.label_sifre.setStyleSheet("background-color: rgb(222, 244, 255); font: 75 8pt \"MS Shell Dlg 2\";")
        self.label_sifre.setText("ŞİFRE")
        
        self.sifre_line = QtWidgets.QLineEdit(self)
        self.sifre_line.setGeometry(QtCore.QRect(170, 120, 141, 22))
        self.sifre_line.setStyleSheet("background-color: rgb(217, 255, 255); font: 75 8pt \"MS Shell Dlg 2\";")
        self.sifre_line.setEchoMode(QLineEdit.Password)
        
        # Ad
        self.label_ad = QtWidgets.QLabel(self)
        self.label_ad.setGeometry(QtCore.QRect(40, 160, 131, 21))
        self.label_ad.setStyleSheet("background-color: rgb(219, 255, 255); font: 75 8pt \"MS Shell Dlg 2\";")
        self.label_ad.setText("AD")
        
        self.ad_line = QtWidgets.QLineEdit(self)
        self.ad_line.setGeometry(QtCore.QRect(170, 160, 141, 22))
        self.ad_line.setStyleSheet("background-color: rgb(207, 255, 250); font: 75 8pt \"MS Shell Dlg 2\";")
        
        # Soyad
        self.label_soyad = QtWidgets.QLabel(self)
        self.label_soyad.setGeometry(QtCore.QRect(40, 200, 131, 21))
        self.label_soyad.setStyleSheet("background-color: rgb(222, 244, 255); font: 75 8pt \"MS Shell Dlg 2\";")
        self.label_soyad.setText("SOYAD")
        
        self.soyad_line = QtWidgets.QLineEdit(self)
        self.soyad_line.setGeometry(QtCore.QRect(170, 200, 141, 22))
        self.soyad_line.setStyleSheet("background-color: rgb(217, 255, 255); font: 75 8pt \"MS Shell Dlg 2\";")
        
        # Telefon
        self.label_telefon = QtWidgets.QLabel(self)
        self.label_telefon.setGeometry(QtCore.QRect(40, 240, 131, 21))
        self.label_telefon.setStyleSheet("background-color: rgb(219, 255, 255); font: 75 8pt \"MS Shell Dlg 2\";")
        self.label_telefon.setText("TELEFON")
        
        self.telefon_line = QtWidgets.QLineEdit(self)
        self.telefon_line.setGeometry(QtCore.QRect(170, 240, 141, 22))
        self.telefon_line.setStyleSheet("background-color: rgb(207, 255, 250); font: 75 8pt \"MS Shell Dlg 2\";")
        
        # Butonlar
        self.kayit_ol = QtWidgets.QPushButton(self)
        self.kayit_ol.setGeometry(QtCore.QRect(210, 300, 91, 31))
        self.kayit_ol.setStyleSheet("background-color: rgb(217, 252, 255); color: rgb(255, 0, 0);")
        self.kayit_ol.setText("KAYIT OL")
        self.kayit_ol.clicked.connect(self.kayit)
        
        self.temizle = QtWidgets.QPushButton(self)
        self.temizle.setGeometry(QtCore.QRect(60, 300, 91, 31))
        self.temizle.setStyleSheet("background-color: rgb(217, 252, 255); color: rgb(255, 0, 0);")
        self.temizle.setText("TEMİZLE")
        self.temizle.clicked.connect(self.sil)
        
        self.giris_yap_buton = QtWidgets.QPushButton(self)
        self.giris_yap_buton.setGeometry(QtCore.QRect(135, 350, 91, 31))
        self.giris_yap_buton.setStyleSheet("background-color: rgb(217, 252, 255); color: rgb(255, 0, 0);")
        self.giris_yap_buton.setText("GİRİŞ YAP")
        self.giris_yap_buton.clicked.connect(self.giris_sayfasina_git)

    def kayit(self):
        tc = self.tc_kimlik_line.text()
        sifre = self.sifre_line.text()
        ad = self.ad_line.text()
        soyad = self.soyad_line.text()
        telefon = self.telefon_line.text()

        if tc and sifre and ad and soyad and telefon:
            try:
                connection = mysql.connector.connect(
                    host='localhost',
                    database='hastane_randevu',
                    user='root',
                    password=''
                )
                cursor = connection.cursor()

                # TC kimlik numarası kontrolü
                cursor.execute("SELECT * FROM kullanicilar WHERE tc_kimlik = %s", (tc,))
                if cursor.fetchone():
                    QMessageBox.warning(None, "Hata", "Bu TC kimlik numarası zaten kayıtlı!")
                    return

                # Yeni kullanıcı kaydı
                sql = """INSERT INTO kullanicilar 
                        (tc_kimlik, sifre, ad, soyad, telefon) 
                        VALUES (%s, %s, %s, %s, %s)"""
                val = (tc, sifre, ad, soyad, telefon)
                cursor.execute(sql, val)
                connection.commit()

                cursor.close()
                connection.close()

                QMessageBox.information(None, "Başarılı", "Kayıt işlemi tamamlandı! Giriş sayfasına yönlendiriliyorsunuz...")
                self.giris_sayfasina_git()

            except Error as e:
                QMessageBox.warning(None, "Hata", f"Veritabanı hatası: {e}")
        else:
            QMessageBox.warning(None, "Hata", "Lütfen tüm alanları doldurun!")

    def sil(self):
        self.tc_kimlik_line.setText("")
        self.sifre_line.setText("")
        self.ad_line.setText("")
        self.soyad_line.setText("")
        self.telefon_line.setText("")

    def giris_sayfasina_git(self):
        from login_ekranı_python import LoginWindow
        self.login = LoginWindow()
        self.login.show()
        self.close()

if __name__ == "__main__":
    try:
        import logolar_rc
    except ImportError:
        print("Uyarı: Logo dosyaları yüklenemedi. Uygulama logosuz devam edecek.")
    
    app = QtWidgets.QApplication(sys.argv)
    window = KayitWindow()
    window.show()
    sys.exit(app.exec_()) 