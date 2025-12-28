from PyQt5 import QtWidgets, uic
from PyQt5.QtWidgets import QMessageBox
from db.db_connect import expenses_col
from datetime import datetime
from PyQt5.QtCore import pyqtSignal
from db.db_connect import categories_col


class HarcamaEklePenceresi(QtWidgets.QDialog):
    harcama_eklendi = pyqtSignal()

    def __init__(self, kullanici):
        super().__init__()
        self.kullanici = kullanici
        uic.loadUi("ui/harcama_ekle.ui", self)
        self.kategorileri_yukle()

        self.pushButton_kaydet.clicked.connect(self.kaydet)
        self.pushButton_iptal.clicked.connect(self.close)

    def kaydet(self):
        ad = self.lineEdit_isim.text()
        tutar_text = self.lineEdit_tutar.text()
        kategori = self.comboBox_kategori.currentText()

        if not ad or not tutar_text:
            QMessageBox.warning(self, "Hata", "Tüm alanları doldurun")
            return
        try:
            tutar = float(tutar_text)
        except ValueError:
            QMessageBox.warning(self, "Hata", "Tutar sayısal olmalı")
            return

        expenses_col.insert_one({
            "kullanici": self.kullanici,
            "ad": ad,
            "tutar": tutar,
            "kategori": kategori,
            "tarih": datetime.now()
        })    
            
        QMessageBox.information(self, "Başarılı", "Harcama kaydedildi")
        self.harcama_eklendi.emit()
        self.close()

    def kategorileri_yukle(self):
        self.comboBox_kategori.clear()

        kategoriler = categories_col.find({
            "kullanici": self.kullanici
        })  

        for k in kategoriler:
            self.comboBox_kategori.addItem(k["kategori"])  
        
