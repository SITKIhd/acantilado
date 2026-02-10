
import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel, QFrame
from PyQt6.QtCore import Qt, QPoint

class CustomBrowserWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        
        # 1. Standart pencere kenarlığını kaldır
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        
        # Pencereyi sürüklemek için ofset değişkeni
        self.drag_pos = QPoint()

        self.initUI()
        self.resize(1000, 600)

    def initUI(self):
        # Ana Widget ve Layout
        central_widget = QWidget()
        central_widget.setObjectName("CentralWidget")
        self.setCentralWidget(central_widget)
        
        # Stil (CSS benzeri) - Modern bir görünüm için
        self.setStyleSheet("""
            QWidget#CentralWidget {
                background-color: #2b2b2b;
                border: 1px solid #444;
                border-radius: 10px;
            }
            QFrame#TitleBar {
                background-color: #333;
                border-top-left-radius: 10px;
                border-top-right-radius: 10px;
            }
            QPushButton {
                background-color: transparent;
                border: none;
                color: #aaa;
                font-size: 14px;
                padding: 10px;
            }
            QPushButton:hover {
                background-color: #444;
                color: white;
            }
            QPushButton#CloseBtn:hover {
                background-color: #d32f2f;
            }
        """)

        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # --- ÖZEL BAŞLIK ÇUBUĞU (Title Bar) ---
        self.title_bar = QFrame()
        self.title_bar.setObjectName("TitleBar")
        # Başlık çubuğunun yüksekliğini sabitle
        self.title_bar.setFixedHeight(40)
        
        title_layout = QHBoxLayout(self.title_bar)
        title_layout.setContentsMargins(10, 0, 0, 0)
        
        # Uygulama Başlığı
        self.lbl_title = QLabel("Özel Tarayıcı")
        self.lbl_title.setStyleSheet("color: white; font-weight: bold;")
        title_layout.addWidget(self.lbl_title)
        
        title_layout.addStretch()

        # Kontrol Butonları
        self.btn_minimize = QPushButton("—")
        self.btn_maximize = QPushButton("☐") # Kare sembolü
        self.btn_close = QPushButton("✕")
        self.btn_close.setObjectName("CloseBtn")

        # Butonları Layout'a ekle
        title_layout.addWidget(self.btn_minimize)
        title_layout.addWidget(self.btn_maximize)
        title_layout.addWidget(self.btn_close)

        # --- SİNYAL VE SLOT BAĞLANTILARI ---
        # 1. Kapatma Butonu
        self.btn_close.clicked.connect(self.close_app)
        
        # 2. Küçültme Butonu
        self.btn_minimize.clicked.connect(self.minimize_app)
        
        # 3. Tam Ekran / Restore Butonu (Toggle)
        self.btn_maximize.clicked.connect(self.toggle_maximize)

        main_layout.addWidget(self.title_bar)
        
        # --- İÇERİK ALANI (Browser View Buraya Gelecek) ---
        content_area = QLabel("Web İçeriği Buraya Gelecek")
        content_area.setAlignment(Qt.AlignmentFlag.AlignCenter)
        content_area.setStyleSheet("color: #666; font-size: 20px;")
        main_layout.addWidget(content_area)

    # --- BUTON FONKSİYONLARI ---

    def close_app(self):
        """Uygulamayı kapatır."""
        self.close()

    def minimize_app(self):
        """Pencereyi simge durumuna küçültür."""
        self.showMinimized()

    def toggle_maximize(self):
        """Pencere tam ekransa normale, normalse tam ekrana çevirir."""
        if self.isMaximized():
            self.showNormal()
            self.btn_maximize.setText("☐")
            # Normal moda dönerken stil gerekirse güncellenebilir (border-radius vs)
            self.centralWidget().setStyleSheet("QWidget#CentralWidget { border-radius: 10px; }")
        else:
            self.showMaximized()
            self.btn_maximize.setText("❐") # Restore sembolü
            # Tam ekranda kenarları düzleştir
            self.centralWidget().setStyleSheet("QWidget#CentralWidget { border-radius: 0px; }")

    # --- SÜRÜKLEME MANTIĞI (Window Dragging) ---

    def mousePressEvent(self, event):
        """Fare tuşuna basıldığında tetiklenir."""
        # Sadece sol tık ile ve başlık çubuğu üzerindeyken sürüklemeye izin ver
        # childAt ile tıklanan widget'ı kontrol ederek butonlara basıldığında sürüklemeyi engelleyebiliriz
        if event.button() == Qt.MouseButton.LeftButton:
            # Tıklanan yer başlık çubuğu mu?
            if self.childAt(event.pos()) == self.lbl_title or self.childAt(event.pos()) == self.title_bar:
                self.drag_pos = event.globalPosition().toPoint() - self.frameGeometry().topLeft()
                event.accept()

    def mouseMoveEvent(self, event):
        """Fare hareket ettiğinde tetiklenir."""
        if event.buttons() == Qt.MouseButton.LeftButton:
            # drag_pos ayarlanmışsa (yani mousePressEvent tetiklenmişse)
            if not self.drag_pos.isNull():
                 # isMaximized kontrolü: Tam ekranken sürüklemeyi engelle veya normale döndür
                if self.isMaximized():
                    # İsterseniz burada sürükleyince otomatik küçültme mantığı ekleyebilirsiniz
                    pass
                else:
                    self.move(event.globalPosition().toPoint() - self.drag_pos)
                    event.accept()

    def mouseReleaseEvent(self, event):
        """Fare tuşu bırakıldığında."""
        self.drag_pos = QPoint()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = CustomBrowserWindow()
    window.show()
    sys.exit(app.exec())
