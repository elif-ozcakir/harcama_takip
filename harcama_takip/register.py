from PyQt5 import QtWidgets, uic
from PyQt5.QtWidgets import QMessageBox 
from db.db_connect import users_col

class RegisterScreen(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/register.ui", self)

        self.pushButton_kaydet.clicked.connect(self.kaydet)
        self.pushButton_iptal.clicked.connect(self.close)

    def kaydet(self):
        username = self.lineEdit_new_username.text()
        password1 = self.lineEdit_new_password.text()
        password2 = self.lineEdit_new_password2.text()

        if not username or not password1 or not password2:
            QMessageBox.warning(self, "Hata", "Boş alan bırakmayın")
            return

        if password1 != password2:
            QMessageBox.warning(self, "Hata", "Şifreler eşleşmiyor")
            return

        if users_col.find_one({"username": username}):
            QMessageBox.warning(self, "Hata", "Bu kullanıcı zaten var")
            return
        
        users_col.insert_one({
            "username": username,
            "password": password1
        })

        QMessageBox.information(self, "Başarılı", "Kayıt oluşturuldu")
        self.close()