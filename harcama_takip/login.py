from PyQt5 import QtWidgets, uic
from PyQt5.QtWidgets import QMessageBox
from db.db_connect import users_col
from ana_pencere import AnaPencere
from register import RegisterScreen

class LoginScreen(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/login.ui", self)

        self.lineEdit_password.setEchoMode(self.lineEdit_password.Password)

        self.pushButton_giris.clicked.connect(self.login)
        self.pushButton_kayitOl.clicked.connect(self.kayit_ac)

    def login(self):
        username = self.lineEdit_username.text()
        password = self.lineEdit_password.text()

        if not username or not password:
            QMessageBox.warning(self, "Hata", "Boş alan bırakmayın")
            return

        user = users_col.find_one({
            "username": username,
            "password": password
        })

        if user:
            self.kullanici = user
            self.accept() #dialog kapansın

        else:
            QMessageBox.warning(self, "Hata", "Bilgiler yanlış")

    def kayit_ac(self):
        self.kayit = RegisterScreen()
        self.kayit.exec_()                



    
