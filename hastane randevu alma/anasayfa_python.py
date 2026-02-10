# -*- coding: utf-8 -*-

from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import QMessageBox, QTableWidget, QTableWidgetItem, QMainWindow
import mysql.connector
from mysql.connector import Error
import sys

class AnasayfaWindow(QMainWindow):
    def __init__(self, tc=None):
        super().__init__()
        self.current_user_tc = tc
        self.setupUi(self)
        
    def setupUi(self, Form):
        self.setWindowTitle("Randevu Sistemi")
        self.setFixedSize(800, 600)
        self.setStyleSheet("background-color: rgb(0, 255, 255);")
        
        # Bölüm seçimi grubu
        self.groupBox_bolum = QtWidgets.QGroupBox(self)
        self.groupBox_bolum.setGeometry(QtCore.QRect(0, 30, 431, 181))
        self.groupBox_bolum.setStyleSheet("font: 75 10pt \"MS Shell Dlg 2\";")
        self.groupBox_bolum.setTitle("BÖLÜM SEÇİN")
        
        self.widget = QtWidgets.QWidget(self.groupBox_bolum)
        self.widget.setGeometry(QtCore.QRect(0, 20, 421, 155))
        self.widget.setObjectName("widget")
        self.gridLayout = QtWidgets.QGridLayout(self.widget)
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.gridLayout.setObjectName("gridLayout")

        self.radioButton_dahiliye = QtWidgets.QRadioButton(self.widget)
        self.radioButton_dahiliye.setStyleSheet("font: 75 10pt \"MS Shell Dlg 2\"; background-color: rgb(255, 255, 255);")
        self.radioButton_dahiliye.setObjectName("radioButton_dahiliye")
        self.gridLayout.addWidget(self.radioButton_dahiliye, 0, 0, 1, 1)

        self.radioButton_kkb = QtWidgets.QRadioButton(self.widget)
        self.radioButton_kkb.setStyleSheet("background-color: rgb(255, 255, 255);")
        self.radioButton_kkb.setObjectName("radioButton_kkb")
        self.gridLayout.addWidget(self.radioButton_kkb, 1, 0, 1, 1)

        self.radioButton_gozhasta = QtWidgets.QRadioButton(self.widget)
        self.radioButton_gozhasta.setStyleSheet("background-color: rgb(255, 255, 255);")
        self.radioButton_gozhasta.setObjectName("radioButton_gozhasta")
        self.gridLayout.addWidget(self.radioButton_gozhasta, 2, 0, 1, 1)

        self.radioButton_kardi = QtWidgets.QRadioButton(self.widget)
        self.radioButton_kardi.setStyleSheet("background-color: rgb(255, 255, 255);")
        self.radioButton_kardi.setObjectName("radioButton_kardi")
        self.gridLayout.addWidget(self.radioButton_kardi, 3, 0, 1, 1)

        self.radioButton_ortopedi = QtWidgets.QRadioButton(self.widget)
        self.radioButton_ortopedi.setStyleSheet("background-color: rgb(255, 255, 255);")
        self.radioButton_ortopedi.setObjectName("radioButton_ortopedi")
        self.gridLayout.addWidget(self.radioButton_ortopedi, 4, 0, 1, 1)

        self.comboBox_doctor = QtWidgets.QComboBox(self)
        self.comboBox_doctor.setGeometry(QtCore.QRect(0, 250, 421, 31))
        self.comboBox_doctor.setStyleSheet("background-color: rgb(255, 255, 255); font: 75 10pt \"MS Shell Dlg 2\";")
        self.comboBox_doctor.setObjectName("comboBox_doctor")

        self.label = QtWidgets.QLabel(self)
        self.label.setGeometry(QtCore.QRect(0, 220, 141, 21))
        self.label.setStyleSheet("font: 75 10pt \"MS Shell Dlg 2\";")
        self.label.setObjectName("label")

        self.comboBox_saat = QtWidgets.QComboBox(self)
        self.comboBox_saat.setGeometry(QtCore.QRect(0, 330, 421, 31))
        self.comboBox_saat.setStyleSheet("background-color: rgb(255, 255, 255); font: 75 10pt \"MS Shell Dlg 2\";")
        self.comboBox_saat.setObjectName("comboBox_saat")

        self.label_2 = QtWidgets.QLabel(self)
        self.label_2.setGeometry(QtCore.QRect(0, 300, 141, 31))
        self.label_2.setStyleSheet("font: 75 10pt \"MS Shell Dlg 2\";")
        self.label_2.setObjectName("label_2")

        self.pushButton = QtWidgets.QPushButton(self)
        self.pushButton.setGeometry(QtCore.QRect(150, 380, 111, 31))
        self.pushButton.setStyleSheet("background-color: rgb(255, 255, 255); color: rgb(170, 0, 0); font: 75 10pt \"MS Shell Dlg 2\";")
        self.pushButton.setObjectName("pushButton")

        # Add table for appointments
        self.table_randevular = QtWidgets.QTableWidget(self)
        self.table_randevular.setGeometry(QtCore.QRect(0, 420, 780, 170))
        self.table_randevular.setStyleSheet("background-color: rgb(255, 255, 255);")
        self.table_randevular.setObjectName("table_randevular")
        self.table_randevular.setColumnCount(5)
        self.table_randevular.setHorizontalHeaderLabels(["TC Kimlik", "Ad Soyad", "Bölüm", "Doktor", "Saat"])
        self.table_randevular.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)

        # Add refresh button
        self.refresh_button = QtWidgets.QPushButton(self)
        self.refresh_button.setGeometry(QtCore.QRect(280, 380, 111, 31))
        self.refresh_button.setStyleSheet("background-color: rgb(255, 255, 255); color: rgb(170, 0, 0); font: 75 10pt \"MS Shell Dlg 2\";")
        self.refresh_button.setObjectName("refresh_button")

        # Çıkış butonu
        self.cikis_button = QtWidgets.QPushButton(self)
        self.cikis_button.setGeometry(QtCore.QRect(700, 20, 80, 30))
        self.cikis_button.setText("Çıkış")
        self.cikis_button.clicked.connect(self.cikis_yap)

        self.retranslateUi(Form)
        QtCore.QMetaObject.connectSlotsByName(Form)

        # Bağlantılar
        self.radioButton_dahiliye.toggled.connect(self.bolumSecildi)
        self.radioButton_kkb.toggled.connect(self.bolumSecildi)
        self.radioButton_gozhasta.toggled.connect(self.bolumSecildi)
        self.radioButton_kardi.toggled.connect(self.bolumSecildi)
        self.radioButton_ortopedi.toggled.connect(self.bolumSecildi)
        self.comboBox_doctor.currentIndexChanged.connect(self.doktorSecildi)
        self.pushButton.clicked.connect(self.randevuAl)
        self.refresh_button.clicked.connect(self.randevulariGoster)

        # Initial load of appointments
        self.randevulariGoster()

    def retranslateUi(self, Form):
        _translate = QtCore.QCoreApplication.translate
        Form.setWindowTitle(_translate("Form", "Randevu Sistemi"))
        self.groupBox_bolum.setTitle(_translate("Form", "BÖLÜM SEÇİN"))
        self.radioButton_dahiliye.setText(_translate("Form", "DAHİLİYE"))
        self.radioButton_kkb.setText(_translate("Form", "KKB"))
        self.radioButton_gozhasta.setText(_translate("Form", "GÖZ HASTALIKLARI"))
        self.radioButton_kardi.setText(_translate("Form", "KARDİYOLOJİ"))
        self.radioButton_ortopedi.setText(_translate("Form", "ORTOPEDİ"))
        self.label.setText(_translate("Form", "DOKTOR SEÇİNİZ"))
        self.label_2.setText(_translate("Form", "SAAT SEÇİNİZ"))
        self.pushButton.setText(_translate("Form", "RANDEVU AL"))
        self.refresh_button.setText(_translate("Form", "RANDEVULARI GÖSTER"))

    def bolumSecildi(self):
        doktorlar = {
            "DAHİLİYE": ["Dr. Ahmet", "Dr. Ayşe", "Dr. Mehmet"," Prof.Dr. Abdullah Orhan "],
            "KKB": ["Dr. Zeynep", "Dr. Can", "Dr. Aslı","Prof.Dr Numan"],
            "GÖZ HASTALIKLARI": ["Dr. Selin", "Dr. Eren", "Dr. Mert","Prof.Dr.Yusuf Orhan"],
            "KARDİYOLOJİ": ["Dr. Halil", "Dr. Burcu", "Dr. Emre","Prof.Dr.Muhammed Orhan "],
            "ORTOPEDİ": ["Dr. Aylin", "Dr. Oğuz", "Dr. Deniz","Prof.Dr Yakup Orhan "]
        }

        secilen = None
        if self.radioButton_dahiliye.isChecked():
            secilen = "DAHİLİYE"
        elif self.radioButton_kkb.isChecked():
            secilen = "KKB"
        elif self.radioButton_gozhasta.isChecked():
            secilen = "GÖZ HASTALIKLARI"
        elif self.radioButton_kardi.isChecked():
            secilen = "KARDİYOLOJİ"
        elif self.radioButton_ortopedi.isChecked():
            secilen = "ORTOPEDİ"

        if secilen:
            self.comboBox_doctor.clear()
            self.comboBox_doctor.addItems(doktorlar[secilen])
            self.comboBox_saat.clear()  # Saatleri temizle

    def doktorSecildi(self):
        saatler = ["09:00", "10:00", "11:00", "13:00", "14:00", "15:00","16:00","17:00"]
        self.comboBox_saat.clear()
        self.comboBox_saat.addItems(saatler)

    def randevulariGoster(self):
        try:
            connection = mysql.connector.connect(
                host='localhost',
                database='hastane_randevu',
                user='root',
                password=''
            )
            cursor = connection.cursor()

            # Get appointments with user information
            if self.current_user_tc:
                # Show only current user's appointments
                sql = """SELECT r.tc_kimlik, k.ad, k.soyad, r.bolum, r.doktor, r.saat 
                        FROM randevular r 
                        JOIN kullanicilar k ON r.tc_kimlik = k.tc_kimlik 
                        WHERE r.tc_kimlik = %s
                        ORDER BY r.saat"""
                cursor.execute(sql, (self.current_user_tc,))
            else:
                # Show all appointments (for admin view)
                sql = """SELECT r.tc_kimlik, k.ad, k.soyad, r.bolum, r.doktor, r.saat 
                        FROM randevular r 
                        JOIN kullanicilar k ON r.tc_kimlik = k.tc_kimlik 
                        ORDER BY r.saat"""
                cursor.execute(sql)

            appointments = cursor.fetchall()

            # Clear and populate table
            self.table_randevular.setRowCount(0)
            for row_num, row_data in enumerate(appointments):
                self.table_randevular.insertRow(row_num)
                # Combine name and surname
                ad_soyad = f"{row_data[1]} {row_data[2]}"
                # Add data to table
                self.table_randevular.setItem(row_num, 0, QTableWidgetItem(str(row_data[0])))
                self.table_randevular.setItem(row_num, 1, QTableWidgetItem(ad_soyad))
                self.table_randevular.setItem(row_num, 2, QTableWidgetItem(row_data[3]))
                self.table_randevular.setItem(row_num, 3, QTableWidgetItem(row_data[4]))
                self.table_randevular.setItem(row_num, 4, QTableWidgetItem(row_data[5]))

            cursor.close()
            connection.close()

        except Error as e:
            QMessageBox.warning(None, "Hata", f"Randevular yüklenirken hata oluştu: {e}")

    def randevuAl(self):
        doktor = self.comboBox_doctor.currentText()
        saat = self.comboBox_saat.currentText()
        bolum = None

        # Get selected department
        if self.radioButton_dahiliye.isChecked():
            bolum = "DAHİLİYE"
        elif self.radioButton_kkb.isChecked():
            bolum = "KKB"
        elif self.radioButton_gozhasta.isChecked():
            bolum = "GÖZ HASTALIKLARI"
        elif self.radioButton_kardi.isChecked():
            bolum = "KARDİYOLOJİ"
        elif self.radioButton_ortopedi.isChecked():
            bolum = "ORTOPEDİ"

        if not self.current_user_tc:
            QMessageBox.warning(None, "Hata", "Kullanıcı bilgisi bulunamadı! Lütfen tekrar giriş yapın.")
            return

        if bolum and doktor and saat:
            try:
                connection = mysql.connector.connect(
                    host='localhost',
                    database='hastane_randevu',
                    user='root',
                    password=''
                )
                cursor = connection.cursor()

                # Check if the time slot is available
                sql = """SELECT * FROM randevular 
                        WHERE doktor = %s AND saat = %s AND bolum = %s"""
                cursor.execute(sql, (doktor, saat, bolum))
                if cursor.fetchone():
                    QMessageBox.warning(None, "Hata", "Bu saat için randevu dolu!")
                    return

                # Check if user already has an appointment at this time
                sql = """SELECT * FROM randevular 
                        WHERE tc_kimlik = %s AND saat = %s"""
                cursor.execute(sql, (self.current_user_tc, saat))
                if cursor.fetchone():
                    QMessageBox.warning(None, "Hata", "Bu saatte zaten bir randevunuz var!")
                    return

                # Insert appointment
                sql = """INSERT INTO randevular (tc_kimlik, bolum, doktor, saat) 
                        VALUES (%s, %s, %s, %s)"""
                cursor.execute(sql, (self.current_user_tc, bolum, doktor, saat))
                connection.commit()

                cursor.close()
                connection.close()

                QMessageBox.information(None, "Başarılı", f"{doktor} için saat {saat}'a randevu alındı.")
                self.randevulariGoster()  # Refresh the table

            except Error as e:
                QMessageBox.warning(None, "Hata", f"Randevu alınırken hata oluştu: {e}")
        else:
            QMessageBox.warning(None, "Eksik Bilgi", "Lütfen bölüm, doktor ve saat seçin.")

    def cikis_yap(self):
        reply = QMessageBox.question(None, 'Çıkış', 
                                   'Çıkış yapmak istediğinizden emin misiniz?',
                                   QMessageBox.Yes | QMessageBox.No, 
                                   QMessageBox.No)
        
        if reply == QMessageBox.Yes:
            from login_ekranı_python import LoginWindow
            self.login = LoginWindow()
            self.login.show()
            self.close()

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = AnasayfaWindow()
    window.show()
    sys.exit(app.exec_())
