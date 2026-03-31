import sys
import cv2
from PyQt5.QtWidgets import (
    QApplication, QLabel, QPushButton, QWidget,
    QVBoxLayout, QHBoxLayout, QComboBox
)
from PyQt5.QtGui import QImage, QPixmap
from PyQt5.QtCore import QTimer, Qt
from PyQt5.QtWidgets import QGridLayout
import gameController

class App(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Advanced UI Overlay")
        self.gc = gameController.Controller()

        # Webcam
        self.cap = cv2.VideoCapture(0)

        # Main video label (fills window)
        self.video_label = QLabel(self)
        self.video_label.setScaledContents(True)

        # Menu button (top-right overlay)
        self.menu_btn = QPushButton("☰", self)
        self.menu_btn.setFixedSize(50, 50)
        self.menu_btn.clicked.connect(self.show_menu)
        self.menu_btn.setStyleSheet("""
            QPushButton {
                background-color: rgba(0,0,0,150);
                color: white;
                font-size: 20px;
                border-radius: 10px;
            }
        """)

        # Overlay menu
        self.menu = QWidget(self)
        self.menu.setStyleSheet("background-color: rgba(0,0,0,200);")
        self.menu.hide()

        grid = QGridLayout()
        grid.setSpacing(15)

        def create_cell(label_text, color):
            cell = QWidget()
            cell.setStyleSheet(f"""
                background-color: {color};
                border-radius: 10px;
                padding: 10px;
            """)
            
            layout = QVBoxLayout()

            label = QLabel(label_text)
            dropdown = QComboBox()
            dropdown.addItems(["dpadL", "dpadU", "dpadD", "dpadR", "A", "B", "X", "Y"])

            layout.addWidget(label)
            layout.addWidget(dropdown)
            cell.setLayout(layout)

            return cell, dropdown

        # Grid settings
        rows = 4
        cols = 2

        colors = ["#FF6B6B", "#6BCB77", "#4D96FF", "#FFD93D", "#845EC2", "#FF9671"]

        self.dropdowns = []

        index = 0
        for r in range(rows):
            for c in range(cols):
                if index >= len(colors):
                    break

                cell, dropdown = create_cell(f"Setting {index+1}", colors[index])
                grid.addWidget(cell, r, c)

                self.dropdowns.append(dropdown)
                index += 1

        # Close button spanning full width
        close_btn = QPushButton("Close Menu")
        close_btn.clicked.connect(self.menu.hide)
        close_btn.setStyleSheet("""
            QPushButton {
                background-color: rgba(0,0,0,255);
                color: white;
                font-size: 20px;
                border-radius: 10px;
            }
        """)

        grid.addWidget(close_btn, rows, 0, 1, cols)

        self.menu.setLayout(grid)


        # Timer for video
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_frame)
        self.timer.start(30)

    def resizeEvent(self, event):
        # Make video fill window
        self.video_label.setGeometry(self.rect())

        # Position menu button (top-right)
        self.menu_btn.move(self.width() - 60, 10)

        # Menu overlay covers everything
        self.menu.setGeometry(self.rect())

    def update_frame(self):
        ret, frame = self.cap.read()
        if not ret:
            return

        # Example: use first dropdown to control effect
        mode = self.dropdowns[0].currentText()

        if mode == "dpadU":
            self.gc.setInput("dpadU", "Open_Palm")
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            frame = cv2.cvtColor(frame, cv2.COLOR_GRAY2RGB)
        elif mode == "A":
            frame = cv2.GaussianBlur(frame, (15, 15), 0)
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            print(self.gc.buttons)
        else:
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        h, w, ch = frame.shape
        qt_img = QImage(frame.data, w, h, ch * w, QImage.Format_RGB888)
        self.video_label.setPixmap(QPixmap.fromImage(qt_img))

    def show_menu(self):
        self.menu.show()

    def closeEvent(self, event):
        self.cap.release()
        event.accept()

app = QApplication(sys.argv)
window = App()
window.showNormal()
sys.exit(app.exec_())