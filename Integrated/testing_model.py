import cv2
import numpy as np
import pandas as pd
import joblib
from ultralytics import YOLO

# Load trained model
test_random_forest = joblib.load("gesture_random_forest.pkl")

# Load YOLO model
model = YOLO("best.pt")

EXPECTED_FEATURES = 63

# Feature names (must match training)
feature_names = [f"f{i}" for i in range(EXPECTED_FEATURES)]

HAND_CONNECTIONS = [
    (0,1),(1,2),(2,3),(3,4),
    (0,5),(5,6),(6,7),(7,8),
    (5,9),(9,10),(10,11),(11,12),
    (9,13),(13,14),(14,15),(15,16),
    (13,17),(17,18),(18,19),(19,20),
    (0,17)
]

fprediction = "None"
no_hand_frames = 0
NO_HAND_THRESHOLD = 3   # frames before resetting

frame_count = 0

cap = cv2.VideoCapture(0)

while cap.isOpened():

    success, frame = cap.read()
    if not success:
        break

    results = model(frame, verbose=False)

    hand_detected = False

    if results[0].keypoints is not None:

        keypoints = results[0].keypoints.xy

        if len(keypoints) > 0:
            hand_detected = True
            no_hand_frames = 0  # reset missing counter

            keypoints = keypoints[0].cpu().numpy()

            landmark_vector = []

            # Normalize relative to wrist
            wrist = keypoints[0]
            for x, y in keypoints:
                landmark_vector.extend([
                    x - wrist[0],
                    y - wrist[1],
                    0
                ])

            if len(landmark_vector) == EXPECTED_FEATURES:

                if frame_count % 4 == 0:

                    input_df = pd.DataFrame([landmark_vector], columns=feature_names)

                    prob = test_random_forest.predict_proba(input_df)[0]
                    best_idx = np.argmax(prob)
                    confidence = prob[best_idx]

                    print(prob)

                    if confidence >= 0.6:
                        fprediction = test_random_forest.classes_[best_idx]
                     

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

    #No hand detected
    if not hand_detected:
        no_hand_frames += 1

        if no_hand_frames > NO_HAND_THRESHOLD:
            last_prediction = "None"

    # Display prediction
    cv2.putText(frame, f"Prediction: {fprediction}", (10,50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,0),2, cv2.LINE_AA)

    cv2.imshow("Gesture Test", frame)

    key = cv2.waitKey(1) & 0xFF
    if key == 27:
        break

cap.release()
cv2.destroyAllWindows()