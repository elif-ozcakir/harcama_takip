#PyQt uygulamasını başlatan ve ilk olarak login ekranını açan dosya

import sys
from PyQt5 import QtWidgets
from login import LoginScreen
from ana_pencere import AnaPencere



if __name__ == "__main__":
    app =QtWidgets.QApplication(sys.argv)

# === GLOBAL TEMA ===

app.setStyleSheet("""
QWidget {
    background-color: #f4f6f8;
    font-size: 10pt;
}

QPushButton {
    background-color: #81C784;
    color: white;
    border: 1px solid #66BB6A;              
    border-radius: 6px;
    padding: 8px 14px;
    font-weight: bold;              
}
                

QLabel#label_aylik_toplam {
    color: #2E7D32;
    font-size: 16pt;
    font-weight: bold;
}                  


/* === TABLO === */
QTableWidget {
    background-color: #ffffff;
    border: 1px solid #81C784;   
    gridline-color: #E8F5E9;
    font-size: 10pt;
    alternate-background-color: #F1F8F4;
}

/* === HÜCRELER === */
QTableWidget::item {
    padding: 8px;             
    border-bottom: 1px solid #e0f2f1;
}

/* === SEÇİLİ SATIR (soft yeşil) === */
QTableWidget::item:selected {
    background-color: #C8E6C9;
    color: black;
}

/* === HEADER === */
QHeaderView::section {
    background-color: #81C784;
    color: white;              
    padding: 8px;
    border: none;
    font-weight: bold;
}                                       

/* === ALTERNATING ROW COLORS === */
QTableWidget {
    alternate-background-color: #f1f8f4;
}                              
    
QLineEdit {
    background-color: #ffffff;
    border: 2px solid #cfd8dc;
    border-radius: 6px;
    padding: 6px 8px;
    font-size: 10pt;
    color: #263238;
}
/* fokus olunca (yazı yazarken) */
                  
QLineEdit:focus {
    border: 2px solid #81C784;
    background-color: #ffffff
}
                                                                                                                                                                                      
""")

#===TEMA BİTTİ===


login = LoginScreen()

if login.exec_() == QtWidgets.QDialog.Accepted:
        ana = AnaPencere(login.kullanici) #ana pencereye kullanıcıyı gönder
        ana.show()
        sys.exit(app.exec_())
else:
        sys.exit()
               
    
    


           


