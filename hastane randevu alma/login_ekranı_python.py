# -*- coding: utf-8 -*-
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import QLineEdit, QMessageBox, QMainWindow, QWidget
import mysql.connector
from mysql.connector import Error
import sys
import os

# Burada hasta_bölüm_seçimi dosyasından Ui_Form'u import ettim.Bağlamak için olmazsa olmaz
from anasayfa_python import AnasayfaWindow as randevusayfasi

class LoginWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        
    def setupUi(self, Form):
        self.setWindowTitle("Giriş Ekranı")
        self.setFixedSize(424, 312)
        self.setStyleSheet("background-color: rgb(170, 255, 255);")
        
        # TC Kimlik
        self.label_tc = QtWidgets.QLabel(self)
        self.label_tc.setGeometry(QtCore.QRect(40, 140, 131, 21))
        self.label_tc.setStyleSheet("background-color: rgb(219, 255, 255); font: 75 8pt \"MS Shell Dlg 2\";")
        self.label_tc.setText("TC KİMLİK NUMARASI")
        
        self.tc_kimlik_line = QtWidgets.QLineEdit(self)
        self.tc_kimlik_line.setGeometry(QtCore.QRect(170, 140, 141, 22))
        self.tc_kimlik_line.setStyleSheet("background-color: rgb(207, 255, 250); font: 75 8pt \"MS Shell Dlg 2\";")
        
        # Şifre
        self.label_sifre = QtWidgets.QLabel(self)
        self.label_sifre.setGeometry(QtCore.QRect(40, 180, 131, 21))
        self.label_sifre.setStyleSheet("background-color: rgb(222, 244, 255); font: 75 8pt \"MS Shell Dlg 2\";")
        self.label_sifre.setText("ŞİFRE")
        
        self.sifre_line = QtWidgets.QLineEdit(self)
        self.sifre_line.setGeometry(QtCore.QRect(170, 180, 141, 22))
        self.sifre_line.setStyleSheet("background-color: rgb(217, 255, 255); font: 75 8pt \"MS Shell Dlg 2\";")
        self.sifre_line.setEchoMode(QLineEdit.Password)
        
        # Başlık
        self.label = QtWidgets.QLabel(self)
        self.label.setGeometry(QtCore.QRect(110, 40, 201, 31))
        self.label.setStyleSheet("font: 75 10pt \"MS Shell Dlg 2\"; color: rgb(170, 0, 0);")
        self.label.setText("VATANDAŞ GİRİŞ EKRANI")
        
        # Butonlar
        self.giris_yap = QtWidgets.QPushButton(self)
        self.giris_yap.setGeometry(QtCore.QRect(210, 220, 91, 31))
        self.giris_yap.setStyleSheet("background-color: rgb(217, 252, 255); color: rgb(255, 0, 0);")
        self.giris_yap.setText("GİRİŞ")
        self.giris_yap.clicked.connect(self.gir)
        
        self.iptalet = QtWidgets.QPushButton(self)
        self.iptalet.setGeometry(QtCore.QRect(60, 220, 91, 31))
        self.iptalet.setStyleSheet("background-color: rgb(217, 252, 255); color: rgb(255, 0, 0);")
        self.iptalet.setText("TEMİZLE")
        self.iptalet.clicked.connect(self.sil)
        
        self.kayit_ol = QtWidgets.QPushButton(self)
        self.kayit_ol.setGeometry(QtCore.QRect(135, 270, 91, 31))
        self.kayit_ol.setStyleSheet("background-color: rgb(217, 252, 255); color: rgb(255, 0, 0);")
        self.kayit_ol.setText("KAYIT OL")
        self.kayit_ol.clicked.connect(self.kayit_sayfasina_git)

    def gir(self):
        tc = self.tc_kimlik_line.text()
        sifre = self.sifre_line.text()

        if tc and sifre:
            try:
                connection = mysql.connector.connect(
                    host='localhost',
                    database='hastane_randevu',
                    user='root',
                    password=''
                )
                cursor = connection.cursor()

                sql = "SELECT * FROM kullanicilar WHERE tc_kimlik = %s AND sifre = %s"
                cursor.execute(sql, (tc, sifre))
                user = cursor.fetchone()

                cursor.close()
                connection.close()

                if user:
                    QMessageBox.information(None, "Giriş Başarılı", "Hoşgeldiniz! Ana sayfaya yönlendiriliyorsunuz...")
                    self.anasayfaya_git(tc)
                else:
                    QMessageBox.warning(None, "Hata", "TC Kimlik veya şifre hatalı!")

            except Error as e:
                QMessageBox.warning(None, "Hata", f"Veritabanı hatası: {e}")
        else:
            QMessageBox.warning(None, "Hata", "Lütfen tüm alanları doldurun!")

    def anasayfaya_git(self, tc):
        from anasayfa_python import AnasayfaWindow
        self.anasayfa = AnasayfaWindow(tc)
        self.anasayfa.show()
        self.close()

    def kayit_sayfasina_git(self):
        from kayit_ekrani_python import KayitWindow
        self.kayit = KayitWindow()
        self.kayit.show()
        self.close()

    def sil(self):
        self.tc_kimlik_line.setText("")
        self.sifre_line.setText("")

if __name__ == "__main__":
    try:
        import logolar_rc
    except ImportError:
        print("Uyarı: Logo dosyaları yüklenemedi. Uygulama logosuz devam edecek.")
    
    app = QtWidgets.QApplication(sys.argv)
    window = LoginWindow()
    window.show()
    sys.exit(app.exec_())
