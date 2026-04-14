import cv2
import numpy as np
import pandas as pd
import joblib
from ultralytics import YOLO

# Load trained Random Forest model
test_random_forest = joblib.load("gesture_random_forest.pkl")

# Load YOLO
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

frame_count = 0
# Webcam
cap = cv2.VideoCapture(0)

while cap.isOpened():

    #checks if successfully opened 
    success, frame = cap.read()
    if not success:
        break

    # Run YOLO pose detection
    results = model(frame, verbose=False)

    #reads if yolo detected keypoints
    if results[0].keypoints is not None:

        keypoints = results[0].keypoints.xy

        if len(keypoints) > 0:

            # Use first detected hand
            keypoints = keypoints[0].cpu().numpy()

            landmark_vector = []

            # Normalize relative to wrist
            wrist = keypoints[0]
            for x, y in keypoints:
                landmark_vector.extend([
                    x - wrist[0],
                    y - wrist[1],
                    0  # YOLO has no Z coordinate
                ])
            if len(landmark_vector) == EXPECTED_FEATURES:
                #predict every 3 frames
                if frame_count % 3 == 0:
                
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

            # Draw landmarks
            for x, y in keypoints:
                cv2.circle(frame, (int(x), int(y)), 5, (0,255,0), -1)

            # Draw skeleton
            for s, e in HAND_CONNECTIONS:
                cv2.line(frame,
                    (int(keypoints[s][0]), int(keypoints[s][1])),
                    (int(keypoints[e][0]), int(keypoints[e][1])),
                    (255,0,0), 2)
        else:
            fprediction = "none"
    # Display prediction
    cv2.putText(frame,f"Prediction: {fprediction}",(10,50),cv2.FONT_HERSHEY_SIMPLEX,1,(0,0,0),2,cv2.LINE_AA)

    cv2.imshow("Gesture Test", frame)

    key = cv2.waitKey(1) & 0xFF
    if key == 27:  # ESC
        break

cap.release()
cv2.destroyAllWindows()