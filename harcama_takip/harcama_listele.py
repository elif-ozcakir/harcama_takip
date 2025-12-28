from PyQt5 import QtWidgets, uic
from db.db_connect import expenses_col
from bson import ObjectId
from PyQt5.QtCore import Qt
from PyQt5.QtCore import pyqtSignal

class HarcamaListelePenceresi(QtWidgets.QDialog):
    harcama_degisti = pyqtSignal()  #bu pencerede harcamalar değiştiğinde haber vereceğim.

    def __init__(self, kullanici):
        super().__init__()
        uic.loadUi("ui/harcama_listele.ui", self)

        self.kullanici = kullanici
        self.listeyi_yukle()
        self.pushButton_sil.clicked.connect(self.harcama_sil)

    def listeyi_yukle(self):
        harcamalar = expenses_col.find({"kullanici": self.kullanici})

        self.tableWidget_harcamalar.setRowCount(0)

        for satir_no, h in enumerate(harcamalar):
            self.tableWidget_harcamalar.insertRow(satir_no)

            item_ad = QtWidgets.QTableWidgetItem(h["ad"])
            item_ad.setData(Qt.UserRole, str(h["_id"]))  #id burada saklanıyor.

            self.tableWidget_harcamalar.setItem(satir_no, 0, item_ad)
            self.tableWidget_harcamalar.setItem(
                satir_no, 1, QtWidgets.QTableWidgetItem(str(h["tutar"]))
            )
            self.tableWidget_harcamalar.setItem(
                satir_no, 2, QtWidgets.QTableWidgetItem(h["kategori"])
            )

    def harcama_sil(self):
        secili_satir = self.tableWidget_harcamalar.currentRow()

        if secili_satir == -1:
             QtWidgets.QMessageBox.warning(self, "Hata", "Silmek için bir harcama seçin")
             return
        
        item = self.tableWidget_harcamalar.item(secili_satir, 0)
        harcama_id = item.data(Qt.UserRole)

        expenses_col.delete_one({"_id": ObjectId(harcama_id)})

        QtWidgets.QMessageBox.information(self, "Başarılı", "Harcama silindi")

        self.listeyi_yukle()  #tabloyu yenile
        self.harcama_degisti.emit() # ana pencereye haber ver