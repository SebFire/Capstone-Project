import cv2
import time
import numpy as np
import mediapipe as mp
from mediapipe.tasks.python import vision
from mediapipe.tasks import python
import joblib
from threading import Thread
import gameController

g= gameController


# Load trained model
test_random_forest = joblib.load("gesture_random_forest.pkl")

# MediaPipe setup
BaseOptions = python.BaseOptions
HandLandmarker = vision.HandLandmarker
HandLandmarkerOptions = vision.HandLandmarkerOptions
VisionRunningMode = vision.RunningMode

latest_result = None

HAND_CONNECTIONS = [
    (0,1),(1,2),(2,3),(3,4),
    (0,5),(5,6),(6,7),(7,8),
    (5,9),(9,10),(10,11),(11,12),
    (9,13),(13,14),(14,15),(15,16),
    (13,17),(17,18),(18,19),(19,20),
    (0,17)
]

def print_result(result, output_image, timestamp_ms):
    global latest_result
    latest_result = result

options = HandLandmarkerOptions(
    base_options=BaseOptions(model_asset_path='hand_landmarker.task'),
    running_mode=VisionRunningMode.LIVE_STREAM,
    num_hands=1,
    result_callback=print_result
)


cap = cv2.VideoCapture(0)

def controller(gest):
    Thread(target=g.dpadL(g.gp, gest))
    Thread(target=g.dpadU(g.gp, gest))
    Thread(target=g.dpadD(g.gp, gest))
    Thread(target=g.dpadR(g.gp, gest))
    Thread(target=g.faceA(g.gp, gest))
    Thread(target=g.faceB(g.gp, gest))
    Thread(target=g.faceX(g.gp, gest))
    Thread(target=g.faceY(g.gp, gest))
    # Thread(target=g.start(g.gp, gest))
    # Thread(target=g.select(g.gp, gest))
    # Thread(target=g.rShoulder(g.gp, gest))
    # Thread(target=g.lShoulder(g.gp, gest))
    # Thread(target=g.rThumb(g.gp, gest))
    # Thread(target=g.lThumb(g.gp, gest))

with HandLandmarker.create_from_options(options) as landmarker:
    frame_count=0
    while cap.isOpened():
        success, frame = cap.read()
        if not success:
            break
    
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)
        timestamp_ms = int(time.time() * 1000)
        landmarker.detect_async(mp_image, timestamp_ms)

        if latest_result and latest_result.hand_landmarks:
            h, w, _ = frame.shape

            for hand_landmarks in latest_result.hand_landmarks:
                landmark_vector = []

                #normalize
                wrist = hand_landmarks[0]
                for lm in hand_landmarks:
                    landmark_vector.extend([
                        lm.x - wrist.x,
                        lm.y - wrist.y,
                        lm.z - wrist.z
                    ])

                if frame_count % 10 == 0:
                
                    prediction = test_random_forest.predict([landmark_vector])[0]
                
                    #get precentages for predcition
                    prob = test_random_forest.predict_proba([landmark_vector])[0]
                    confidence = max(prob)
                    print(prob)
                    if confidence >= 0.5:
                        fprediction = prediction
                    else:
                        fprediction = "none"
                print(fprediction)
                frame_count += 1

                for lm in hand_landmarks:
                    x_px = int(lm.x * w)
                    y_px = int(lm.y * h)
                    cv2.circle(frame, (x_px, y_px), 5, (0,255,0), -1)

                for start_idx, end_idx in HAND_CONNECTIONS:
                    cv2.line(frame,
                             (int(hand_landmarks[start_idx].x * w), int(hand_landmarks[start_idx].y * h)),
                             (int(hand_landmarks[end_idx].x * w), int(hand_landmarks[end_idx].y * h)),
                             (255,0,0), 2)

                controller(fprediction)
                
                cv2.putText(frame,f"Prediction: {fprediction}",(0, 50),cv2.FONT_HERSHEY_SIMPLEX,1,(0,255,0),1, cv2.LINE_AA)
        else:
            g.clear()

        cv2.imshow("Gesture Test", frame)

        key = cv2.waitKey(1) & 0xFF
        if key == 27:  # ESC to exit
            break

cap.release()
cv2.destroyAllWindows()
