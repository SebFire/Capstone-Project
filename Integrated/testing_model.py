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
fprediction = "none" 

cap = cv2.VideoCapture(0)

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        break

    frame_count += 1

    results = model(frame, verbose=False)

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

            if len(landmark_vector) == EXPECTED_FEATURES:
                if frame_count % 2 == 0:
                    prediction = test_random_forest.predict([landmark_vector])[0]
                    prob = test_random_forest.predict_proba([landmark_vector])[0]
                    confidence = max(prob)

                    classes = test_random_forest.classes_
                    for label, p in zip(classes, prob):
                        print(f"{label}: {p:.2%}")

                    fprediction = prediction if confidence >= 0.5 else "none"
                    print(f"→ {fprediction}")

            # Draw landmarks
            for x, y in keypoints:
                cv2.circle(frame, (int(x), int(y)), 5, (0, 255, 0), -1)

            # Draw skeleton
            for s, e in HAND_CONNECTIONS:
                cv2.line(frame,
                    (int(keypoints[s][0]), int(keypoints[s][1])),
                    (int(keypoints[e][0]), int(keypoints[e][1])),
                    (255, 0, 0), 2)
        else:
            fprediction = "none"

    cv2.putText(frame, f"Prediction: {fprediction}", (10, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2, cv2.LINE_AA)

    cv2.imshow("Gesture Test", frame)

    if cv2.waitKey(1) & 0xFF == 27:  # ESC
        break

cap.release()
cv2.destroyAllWindows()