import cv2
import time
import numpy as np
import sys
import math
import mediapipe as mp
from mediapipe.tasks.python import vision
from mediapipe.tasks import python
import joblib
from ultralytics import YOLO
from threading import Thread
import gameController
from PyQt5.QtWidgets import (
    QApplication, QLabel, QPushButton,
    QVBoxLayout, QWidget, QComboBox
)
from PyQt5.QtGui import QImage, QPixmap
from PyQt5.QtCore import QTimer, Qt
from PyQt5.QtWidgets import QGridLayout, QSlider


# Load trained model
test_random_forest = joblib.load("gesture_random_forest.pkl")

# # MediaPipe setup
# BaseOptions = python.BaseOptions
# HandLandmarker = vision.HandLandmarker
# HandLandmarkerOptions = vision.HandLandmarkerOptions
# VisionRunningMode = vision.RunningMode

# latest_result = None

model = YOLO("best.pt")


EXPECTED_FEATURES = 63  # 21 keypoints × (x,y,z)

HAND_CONNECTIONS = [
    (0,1),(1,2),(2,3),(3,4),
    (0,5),(5,6),(6,7),(7,8),
    (5,9),(9,10),(10,11),(11,12),
    (9,13),(13,14),(14,15),(15,16),
    (13,17),(17,18),(18,19),(19,20),
    (0,17)
]

# def print_result(result, output_image, timestamp_ms):
#     global latest_result
#     latest_result = result

# options = HandLandmarkerOptions(
#     base_options=BaseOptions(model_asset_path='hand_landmarker.task'),
#     running_mode=VisionRunningMode.LIVE_STREAM,
#     num_hands=1,
#     result_callback=print_result
# )


class App(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Gesture Controller")

        # OpenCV + MediaPipe
        self.cap = cv2.VideoCapture(0)
        
        width = self.cap.get(cv2.CAP_PROP_FRAME_WIDTH)
        height = self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
        self.aspect_ratio = width / height
        min_width = 1000
        min_height = int(min_width / self.aspect_ratio)
        self.setMinimumSize(min_width, min_height)
        
        # self.landmarker = HandLandmarker.create_from_options(options)
        self.gc = gameController.Controller()
        self.frame_count = 0
        self.fprediction = "none" 

        # Video display
        self.video_label = QLabel(self)
        self.video_label.setScaledContents(True)
        
        # Overlay menu (GRID)
        self.configMenu = QWidget(self)
        self.configMenu.setStyleSheet("background-color: rgba(0,0,0,200);")
        self.configMenu.hide()

        # Menu button
        self.configMenu_btn = QPushButton("Config Menu", self)
        self.configMenu_btn.setFixedSize(120, 50)
        self.configMenu_btn.clicked.connect(self.show_menu)
        self.configMenu_btn.setStyleSheet("""
            QPushButton {
                background-color: rgba(0,0,0,150);
                color: white;
                font-size: 20px;
                border-radius: 10px;
            }
        """)
        
        # Slider menu
        self.sliderMenu = QWidget(self)
        self.sliderMenu.setStyleSheet("background-color: rgba(0,0,0,200);")
        self.sliderMenu.hide()
        
        # Menu button
        self.sliderMenu_btn = QPushButton("☰", self)
        self.sliderMenu_btn.setFixedSize(50, 50)
        self.sliderMenu_btn.clicked.connect(self.show_slider_menu)
        self.sliderMenu_btn.setStyleSheet("""
            QPushButton {
                background-color: rgba(0,0,0,150);
                color: white;
                font-size: 20px;
                border-radius: 10px;
            }
        """)

        grid = QGridLayout()
        self.dropdowns = []
        


        def create_cell(name, color, i):
            cell = QWidget()
            cell.setStyleSheet(f"background-color: {color}; border-radius: 10px;")
            cell.setMaximumSize(250, 200)
            layout = QVBoxLayout()
            label = QLabel(name)
            label.setStyleSheet("font-size: 30px;")
            label.setAlignment(Qt.AlignCenter)
            
            dropdown = QComboBox()
            dropdown.addItems(self.buttons)
            dropdown.setStyleSheet("""
                QComboBox {
                    font-size: 20px;
                    background-color: rgba(255,255,255,50);
                    min-height: 40px;
                    min-width: 100px;
                }
            """)
            dropdown.setCurrentIndex(i)
            
            layout.addWidget(label)
            layout.addWidget(dropdown)
            layout.setAlignment(Qt.AlignCenter)
            layout.setSpacing(10)
            
            cell.setLayout(layout)

            return cell, dropdown

        colors = ["#FF6B6B", "#FF6B6B", "#FF6B6B", "#FF6B6B", "#6BCB77", "#6BCB77", "#6BCB77", "#6BCB77", "#4D96FF", "#4D96FF", "#4D96FF", "#4D96FF", "#CD6EEA", "#CD6EEA", "#CD6EEA", "#CD6EEA"]
        self.buttons = ["dpadD", "dpadL", "dpadU", "dpadR", "A", "B", "X", "Y", "R1", "R2", "L1", "L2", "start", "select", "L3", "R3"]
        self.gestures = ["DOWN", "LEFT", "UP", "RIGHT", "Pointer", "Middle", "Ring", "Pinky", "Shift_Pointer", "Shift_Middle", "Shift_Ring", "Shift_Pinky", "Thumb_Up", "Thumb_Down", "None", "None"]

        index = 0
        for r in range(4):
            for c in range(4):
                cell, dd = create_cell(self.gestures[index], colors[index], index)
                grid.addWidget(cell, r, c)
                self.dropdowns.append(dd)
                index += 1

        close_btn = QPushButton("Close Config Menu")
        close_btn.clicked.connect(self.close_config_menu)
        close_btn.setStyleSheet("""
            QPushButton {
                background-color: rgba(255,255,255,255);
                color: black;
                font-size: 30px;
                border-radius: 10px;
                min-height: 50px
            }
        """)
        grid.addWidget(close_btn, 4, 0, 1, 4)
        grid.setContentsMargins(10, 10, 10, 10)

        self.configMenu.setLayout(grid)
        
        slider_label = QLabel("")
        slider_label.setAlignment(Qt.AlignCenter)
        slider_label.setStyleSheet("background-color: rgba(0,0,0,0); font-size: 30px;")
        slider_label.setAlignment(Qt.AlignCenter)

        self.cr = int(math.sqrt((width/2)*(width/2) + (height/2)*(height/2))/3.5)
        
        self.slider = QSlider(Qt.Horizontal)
        self.slider.setMinimum(10)
        self.slider.setMaximum(int(height/2))
        self.slider.setStyleSheet("background-color: rgba(0,0,0,0);")
        
        self.slider.setValue(self.cr)
        self.slider.valueChanged.connect(self.update_radius)
        
        close_slider_button = QPushButton("Close Slider Menu")
        close_slider_button.clicked.connect(self.close_slider_menu)
        close_slider_button.setStyleSheet("""
            QPushButton {
                background-color: rgba(255,255,255,255);
                color: black;
                font-size: 30px;
                border-radius: 10px;
                min-height: 50px
            }
        """)
        
        menu_layout = QGridLayout()
        menu_layout.addWidget(slider_label)
        menu_layout.addWidget(self.slider)
        menu_layout.addWidget(close_slider_button)
        
        self.sliderMenu.setLayout(menu_layout)
        
        self.fingButton = {
            "LEFT" : "dpadL",
            "UP" : "dpadU",
            "DOWN" : "dpadD",
            "RIGHT" : "dpadR",
            "Pointer" : "A",
            "Middle" : "B",
            "Ring" : "X",
            "Pinky" : "Y",
            "Shift_Pointer" : "R1",
            "Shift_Middle" : "R2",
            "Shift_Ring" : "L1",
            "Shift_Pinky" : "L2",
            "Thumb_Up" : "start",
            "Thumb_Down" : "select",
            "None" : "R3",
            "None" : "L3"
        }

        # Timer loop
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_frame)
        self.timer.start(30)

    def resizeEvent(self, event):
        w = max(event.size().width(), self.minimumWidth())
        h = int(w / self.aspect_ratio)

        if h < self.minimumHeight():
            h = self.minimumHeight()
            w = int(h * self.aspect_ratio)
        
        Qt.KeepAspectRatio
        self.resize(w, h)
        
        self.video_label.setGeometry(self.rect())
        self.configMenu.setGeometry(self.rect())
        self.configMenu_btn.move(self.width() - 130, 10)
        self.sliderMenu.setGeometry(self.rect())
        self.sliderMenu_btn.move(10, 10)


    def update_frame(self):
        ret, frame = self.cap.read()
        if not ret:
            return
        frame = cv2.flip(frame, 1)
        
        results = model(frame, verbose=False)
        
        if self.configMenu.isVisible():
            i=0
            for g in self.gestures:
                self.fingButton[g] = self.dropdowns[i].currentText()
                i+=1
        
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)
        timestamp_ms = int(time.time() * 1000)
        
        h, w, ch = frame.shape
        (cx, cy) = (w // 2, h // 2)
        
        circle_radius = self.cr
        
        colors = [(200, 0, 0), (0, 0, 200), (200, 0, 0), (0, 0, 200)]
        
        cv2.circle(frame, (cx, cy), circle_radius, (255, 255, 255), 2)
        shift=-math.pi/6
        alpha=0.3
        sections = []
        for i in range(4):
            
            angle1 = math.pi/4 + i*math.pi/2
            angle2 = 3*math.pi/4 + i*math.pi/2
            
            # Point on circle edge
            x_edge1 = int(cx + circle_radius * math.cos(angle1))
            y_edge1 = int(cy + circle_radius * math.sin(angle1))
            
            x_edge2 = int(cx + circle_radius * math.cos(angle2))
            y_edge2 = int(cy + circle_radius * math.sin(angle2))

            # End of line (extend outward)
            x_end1 = int(x_edge1 + 1500 * math.cos(angle1+shift))
            y_end1 = int(y_edge1 + 1500 * math.sin(angle1+shift))
            
            x_end2 = int(x_edge2 + 1500 * math.cos(angle2-shift))
            y_end2 = int(y_edge2 + 1500 * math.sin(angle2-shift))
                
            # Draw line
            cv2.line(frame, (x_edge1, y_edge1), (x_end1, y_end1), colors[i], 2)
            cv2.line(frame, (x_edge2, y_edge2), (x_end2, y_end2), colors[i], 2)
            
            pts = np.array([
                [x_edge1, y_edge1],
                [x_end1, y_end1],
                [x_end2, y_end2],
                [x_edge2, y_edge2],
            ], np.int32)
            sections.append(pts)
        
        # self.landmarker.detect_async(mp_image, timestamp_ms)

        # global latest_result

        # if latest_result and latest_result.hand_landmarks:

        #     for hand_landmarks in latest_result.hand_landmarks:
        #         landmark_vector = []

        #         wrist = hand_landmarks[0]
        #         for lm in hand_landmarks:
        #             landmark_vector.extend([
        #                 lm.x - wrist.x,
        #                 lm.y - wrist.y,
        #                 lm.z - wrist.z
        #             ])
        if results[0].keypoints is not None:
            keypoints = results[0].keypoints.xy

            if len(keypoints) > 0:
                keypoints = keypoints[0].cpu().numpy()

                landmark_vector = []
                wrist = keypoints[0]
                for x, y in keypoints:
                    landmark_vector.extend([
                        x - wrist[0],
                        y - wrist[1],
                        0
                    ])
                
                x=int((keypoints[9][0]))
                y=int((keypoints[9][1]))
                wx=x-cx
                wy=y-cy
                dist= math.sqrt(wx*wx+wy*wy)
                
                if dist<circle_radius:
                    self.gc.releaseDpad()
                    overlay = frame.copy()
                    cv2.circle(overlay, (cx, cy), circle_radius, (255,255,255), -1)
                    frame = cv2.addWeighted(overlay, alpha, frame, 1 - alpha, 0)
                else:
                    overlay = frame.copy()
                    outD= cv2.pointPolygonTest(sections[0], (x, y), False)
                    outL= cv2.pointPolygonTest(sections[1], (x, y), False)
                    outU= cv2.pointPolygonTest(sections[2], (x, y), False)
                    outR= cv2.pointPolygonTest(sections[3], (x, y), False)
                    
                    if outD>=0:
                        self.gc.pressBTInputs(self.fingButton["DOWN"])
                        cv2.fillPoly(overlay, [sections[0]], colors[0])
                        cv2.circle(overlay, (cx, cy), circle_radius, (0,0,0), -1)
                        frame = cv2.addWeighted(overlay, alpha, frame, 1 - alpha, 0)
                    else:
                        self.gc.releaseBTInputs(self.fingButton["DOWN"])
                    
                    if outL>=0:
                        self.gc.pressBTInputs(self.fingButton["LEFT"])
                        cv2.fillPoly(overlay, [sections[1]], colors[1])
                        cv2.circle(overlay, (cx, cy), circle_radius, (0,0,0), -1)
                        frame = cv2.addWeighted(overlay, alpha, frame, 1 - alpha, 0)
                    else:
                        self.gc.releaseBTInputs(self.fingButton["LEFT"])
                    
                    if outU>=0:
                        self.gc.pressBTInputs(self.fingButton["UP"])
                        cv2.fillPoly(overlay, [sections[2]], colors[2])
                        cv2.circle(overlay, (cx, cy), circle_radius, (0,0,0), -1)
                        frame = cv2.addWeighted(overlay, alpha, frame, 1 - alpha, 0)
                    else:
                        self.gc.releaseBTInputs(self.fingButton["UP"])
                        
                    if outR>=0:
                        self.gc.pressBTInputs(self.fingButton["RIGHT"])
                        cv2.fillPoly(overlay, [sections[3]], colors[3])
                        cv2.circle(overlay, (cx, cy), circle_radius, (0,0,0), -1)
                        frame = cv2.addWeighted(overlay, alpha, frame, 1 - alpha, 0)
                    else:
                        self.gc.releaseBTInputs(self.fingButton["RIGHT"])
                    
                    
                if len(landmark_vector) == EXPECTED_FEATURES:
                    prediction = test_random_forest.predict([landmark_vector])[0]
                    prob = test_random_forest.predict_proba([landmark_vector])[0]
                    confidence = max(prob)

                    classes = test_random_forest.classes_
                    for label, p in zip(classes, prob):
                        print(f"{label}: {p:.2%}")

                    self.fprediction = prediction if confidence >= 0.5 else "none"
                    print(f"→ {self.fprediction}")
                    
                    pointer=int(keypoints[8][1])>int(keypoints[5][1])
                    middle=int(keypoints[12][1])>int(keypoints[9][1])
                    ring=int(keypoints[16][1])>int(keypoints[13][1])
                    pinky=int(keypoints[20][1])>int(keypoints[17][1])
                    thumbShift=(int(keypoints[5][0])<int(keypoints[9][0]) and int(keypoints[4][0])>int(keypoints[2][0])) or (int(keypoints[5][0])>int(keypoints[9][0]) and int(keypoints[4][0])<int(keypoints[2][0]))
                    gest=int(keypoints[5][1])>int(keypoints[0][1]) or int(keypoints[17][1])>int(keypoints[0][1])
                    
                    if gest:
                        if self.fprediction=="Thumbs_Up":
                            self.gc.pressBTInputs(self.fingButton["Thumb_Up"])
                        else:
                            self.gc.releaseBTInputs(self.fingButton["Thumb_Up"])
                        if self.fprediction=="Thumbs_Down":
                            self.gc.pressBTInputs(self.fingButton["Thumb_Down"])
                        else:
                            self.gc.releaseBTInputs(self.fingButton["Thumb_Down"])
                        self.gc.releaseBTInputs(self.fingButton["Pointer"])
                        self.gc.releaseBTInputs(self.fingButton["Middle"])
                        self.gc.releaseBTInputs(self.fingButton["Ring"])
                        self.gc.releaseBTInputs(self.fingButton["Pinky"])
                        self.gc.releaseBTInputs(self.fingButton["Shift_Pointer"])
                        self.gc.releaseBTInputs(self.fingButton["Shift_Middle"])
                        self.gc.releaseBTInputs(self.fingButton["Shift_Ring"])
                        self.gc.releaseBTInputs(self.fingButton["Shift_Pinky"])
                    else:
                        if thumbShift:
                            if pointer:
                                self.gc.pressBTInputs(self.fingButton["Shift_Pointer"])
                            else:
                                self.gc.releaseBTInputs(self.fingButton["Shift_Pointer"])
                            if middle:
                                self.gc.pressBTInputs(self.fingButton["Shift_Middle"])
                            else:
                                self.gc.releaseBTInputs(self.fingButton["Shift_Middle"])
                            if ring:
                                self.gc.pressBTInputs(self.fingButton["Shift_Ring"])
                            else:
                                self.gc.releaseBTInputs(self.fingButton["Shift_Ring"])
                            if pinky:
                                self.gc.pressBTInputs(self.fingButton["Shift_Pinky"])
                            else:
                                self.gc.releaseBTInputs(self.fingButton["Shift_Pinky"])
                            self.gc.releaseBTInputs(self.fingButton["Pointer"])
                            self.gc.releaseBTInputs(self.fingButton["Middle"])
                            self.gc.releaseBTInputs(self.fingButton["Ring"])
                            self.gc.releaseBTInputs(self.fingButton["Pinky"])
                        else:
                            if pointer:
                                self.gc.pressBTInputs(self.fingButton["Pointer"])
                            else:
                                self.gc.releaseBTInputs(self.fingButton["Pointer"])
                            if middle:
                                self.gc.pressBTInputs(self.fingButton["Middle"])
                            else:
                                self.gc.releaseBTInputs(self.fingButton["Middle"])
                            if ring:
                                self.gc.pressBTInputs(self.fingButton["Ring"])
                            else:
                                self.gc.releaseBTInputs(self.fingButton["Ring"])
                            if pinky:
                                self.gc.pressBTInputs(self.fingButton["Pinky"])
                            else:
                                self.gc.releaseBTInputs(self.fingButton["Pinky"])
                            self.gc.releaseBTInputs(self.fingButton["Shift_Pointer"])
                            self.gc.releaseBTInputs(self.fingButton["Shift_Middle"])
                            self.gc.releaseBTInputs(self.fingButton["Shift_Ring"])
                            self.gc.releaseBTInputs(self.fingButton["Shift_Pinky"])
                else:
                    self.gc.clear()

                    
                # Draw landmarks
                for x, y in keypoints:
                    cv2.circle(frame, (int(x), int(y)), 5, (0, 255, 0), -1)

                # Draw skeleton
                for s, e in HAND_CONNECTIONS:
                    cv2.line(frame,
                        (int(keypoints[s][0]), int(keypoints[s][1])),
                        (int(keypoints[e][0]), int(keypoints[e][1])),
                        (255, 0, 0), 2)

                
                
                
                # self.inputs(self.fprediction)
            else:
                self.gc.clear()
                self.fprediction = "none"
        else:
            self.gc.clear()
            self.fprediction = "none"
        
        cv2.putText(frame, f"Prediction: {self.fprediction}", (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2, cv2.LINE_AA)

        # Convert to Qt image
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        qt_img = QImage(frame.data, w, h, ch*w, QImage.Format_RGB888)
        self.video_label.setPixmap(QPixmap.fromImage(qt_img))
    
        
    def inputs(self, gest):
        Thread(target=self.gc.BTInputs("A", gest))
        Thread(target=self.gc.BTInputs("B", gest))
        Thread(target=self.gc.BTInputs("X", gest))
        Thread(target=self.gc.BTInputs("Y", gest))
        Thread(target=self.gc.BTInputs("R1", gest))
        Thread(target=self.gc.BTInputs("R2", gest))
        Thread(target=self.gc.BTInputs("L1", gest))
        Thread(target=self.gc.BTInputs("L2", gest))
        Thread(target=self.gc.BTInputs("start", gest))
        Thread(target=self.gc.BTInputs("select", gest))
        Thread(target=self.gc.BTInputs("R3", gest))
        Thread(target=self.gc.BTInputs("L3", gest))

    def show_menu(self):
        self.configMenu.show()
        self.configMenu_btn.hide()
        self.sliderMenu_btn.hide()
    
    def show_slider_menu(self):
        self.sliderMenu.show()
        self.sliderMenu_btn.hide()
        self.configMenu_btn.hide()
    
    def close_config_menu(self):
        self.configMenu.hide()
        self.configMenu_btn.show()
        self.sliderMenu_btn.show()
    
    def update_radius(self, value):
        self.cr = value
        
    def close_slider_menu(self):
        self.sliderMenu.hide()
        self.configMenu_btn.show()
        self.sliderMenu_btn.show()

    def closeEvent(self, event):
        self.cap.release()
        # self.landmarker.close()
        event.accept()


app = QApplication(sys.argv)
window = App()
window.show()
sys.exit(app.exec_())