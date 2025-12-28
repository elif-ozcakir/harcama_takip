from PyQt5 import QtWidgets, uic
from harcama_ekle import HarcamaEklePenceresi
from harcama_listele import HarcamaListelePenceresi
from db.db_connect import expenses_col  #mongodb sorgusu için
from datetime import datetime  #ay hesaplamak için
from kategori_ekle import KategoriEklePenceresi
from kategori_listele import KategoriListelePenceresi


class AnaPencere(QtWidgets.QMainWindow):
    def __init__(self, kullanici):
        super().__init__()
        self.kullanici = kullanici
        uic.loadUi("ui/ana_pencere.ui", self)

        self.pushButton_harcama_ekle.clicked.connect(self.harcama_ekle)
        self.pushButton_harcama_listele.clicked.connect(self.harcama_listele)
        self.aylik_toplam_hesapla()
        self.pushButton_cikis.clicked.connect(self.cikis_yap)
        self.kategori_bazli_toplam_hesapla()
        self.pushButton_kategori_ekle.clicked.connect(self.kategori_ekle)
        self.pushButton_kategori_sil.clicked.connect(self.kategori_sil
                                                     )

    def harcama_ekle(self):
        self.harcama_ekle_pencere = HarcamaEklePenceresi(self.kullanici)
        self.harcama_ekle_pencere.harcama_eklendi.connect(self.verileri_yenile)
        self.harcama_ekle_pencere.exec()

    def harcama_listele(self):
        pencere = HarcamaListelePenceresi(self.kullanici) 
        pencere.harcama_degisti.connect(self.verileri_yenile)
        pencere.exec_() 


    def aylik_toplam_hesapla(self):
        bugun = datetime.now()

        ay_baslangic = datetime(bugun.year, bugun.month, 1)

        if bugun.month == 12:
            ay_bitis = datetime(bugun.year + 1, 1, 1)
        else:
            ay_bitis = datetime(bugun.year, bugun.month + 1, 1)

        harcamalar = expenses_col.find({
            "kullanici": self.kullanici,
            "tarih": {
                "$gte": ay_baslangic,       #ay sınırlarını bulur mongo dbden çeker toplamı hesaplar.
                "$lt": ay_bitis
            }
        })  

        toplam = 0
        for h in harcamalar:
            toplam += h["tutar"]

        self.label_aylik_toplam.setText(f"Bu ay toplam: {toplam} ₺")             

    def kategori_bazli_aylik_toplam(self):
        bugun = datetime.now()
        ay_baslangic = datetime(bugun.year, bugun.month, 1)

        if bugun.month == 12:
            ay_bitis = datetime(bugun.year + 1, 1, 1)
        else:
            ay_bitis = datetime(bugun.year, bugun.month + 1, 1)

        pipeline = [
            {
                "$match": {  #kullanıcı ve tarih filtrelenir
                    "kullanici": self.kullanici,
                    "tarih": {
                        "$gte": ay_baslangic,
                        "$lt": ay_bitis
                    }
                }
            },
            {
                "$group": {   #kategoriye göre gruplanıp toplam tutar hesaplanır
                    "_id": "$kategori",
                    "toplam": {"$sum": "$tutar"}     #bu ayın harcamalarını alır kategoriye göre hesaplar liste döndürür.
                }
            }
        ]
        return list(expenses_col.aggregate(pipeline))
    

     

    def cikis_yap(self):
        self.close() #ana pencereyi kapat

    
    def kategori_bazli_toplam_hesapla(self):
        bugun = datetime.now()
        ay_baslangic = datetime(bugun.year, bugun.month, 1)

        if bugun.month == 12:
            ay_bitis = datetime(bugun.year + 1, 1, 1)
        else:
            ay_bitis = datetime(bugun.year, bugun.month + 1, 1) 

        pipeline = [
            {
                "$match": {
                    "kullanici": self.kullanici,
                    "tarih": {
                        "$lt": ay_bitis
                    }
                }
            },
            {
                "$group": {
                    "_id": "$kategori",
                    "toplam": {"$sum": "$tutar"}
                }
            }
        ] 

        sonuc = expenses_col.aggregate(pipeline)

        self.tableWidget_kategori_toplam.setRowCount(0)

        for satir_no, veri in enumerate(sonuc):
            self.tableWidget_kategori_toplam.insertRow(satir_no)

            self.tableWidget_kategori_toplam.setItem(
                satir_no, 0, QtWidgets.QTableWidgetItem(veri["_id"])
            )      
            self.tableWidget_kategori_toplam.setItem(
                satir_no, 1, QtWidgets.QTableWidgetItem(str(veri["toplam"]))
            )


    def verileri_yenile(self):
        self.aylik_toplam_hesapla()
        self.kategori_bazli_toplam_hesapla()  

    def kategori_ekle(self):
        pencere = KategoriEklePenceresi(self.kullanici)
        pencere.exec_()

    def kategori_sil(self):
        pencere = KategoriListelePenceresi(self.kullanici)
        pencere.exec_()    

              

    