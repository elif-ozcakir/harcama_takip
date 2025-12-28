from PyQt5 import QtWidgets, uic
from PyQt5.QtWidgets import QMessageBox
from db.db_connect import categories_col
from bson import ObjectId
from PyQt5.QtCore import Qt

class KategoriListelePenceresi(QtWidgets.QDialog):
    def __init__(self, kullanici):
        super().__init__()
        self.kullanici = kullanici
        uic.loadUi("ui/kategori_listele.ui", self)

        self.kategorileri_yukle()
        self.pushButton_sil.clicked.connect(self.kategori_sil)

    def kategorileri_yukle(self):
        self.tableWidget_kategoriler.setRowCount(0)

        kategoriler = categories_col.find({
            "kullanici": self.kullanici
        })

        for satir, k in enumerate(kategoriler):
            self.tableWidget_kategoriler.insertRow(satir)
            
            item = QtWidgets.QTableWidgetItem(k["kategori"])
            item.setData(Qt.UserRole, str(k["_id"]))   #id saklıyoruz

            self.tableWidget_kategoriler.setItem(satir, 0, item)

    def kategori_sil(self):
        secili_satir = self.tableWidget_kategoriler.currentRow()

        if secili_satir == -1:
            QMessageBox.warning(self, "Hata", "Silmek için kategori seçin")
            return

        item = self.tableWidget_kategoriler.item(secili_satir, 0)
        kategori_id = item.data(Qt.UserRole)   

        cevap = QMessageBox.question(
            self,
            "Onay",
            "Bu kategoriyi silmek istiyor musunuz?",
            QMessageBox.Yes | QMessageBox.No
        )     

        if cevap == QMessageBox.Yes:
            categories_col.delete_one({
                "_id": ObjectId(kategori_id)
            })

            QMessageBox.information(self, "Başarılı", "Kategori silindi")
            self.kategorileri_yukle()


