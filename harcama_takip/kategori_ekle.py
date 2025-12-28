from PyQt5 import QtWidgets, uic
from PyQt5.QtWidgets import QMessageBox
from db.db_connect import categories_col

class KategoriEklePenceresi(QtWidgets.QDialog):
    def __init__(self, kullanici):
        super().__init__()
        self.kullanici = kullanici
        uic.loadUi("ui/kategori_ekle.ui", self)

        self.pushButton_kaydet.clicked.connect(self.kaydet)
        self.pushButton_iptal.clicked.connect(self.close)

    def kaydet(self):
        kategori = self.lineEdit_kategori.text()

        if not kategori:
            QMessageBox.warning(self, "Hata", "Kategori boş olamaz.")
            return

        if categories_col.find_one({
            "kullanici": self.kullanici,
            "kategori": kategori
        }):
            QMessageBox.warning(self, "Hata","Bu kategori zaten var")
            return
        
        categories_col.insert_one({
            "kullanici": self.kullanici,
            "kategori": kategori
        })

        QMessageBox.information(self, "Başarılı", "Kategori eklendi")
        self.accept()