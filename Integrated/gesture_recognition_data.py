import cv2
import time
import numpy as np
import pandas as pd
import os
from ultralytics import YOLO

model = YOLO("best.pt")

data = []
labels = []

current_label = "None"
frame_count = 0

EXPECTED_FEATURES = 63  # 21 landmarks × xyz

HAND_CONNECTIONS = [
    (0,1),(1,2),(2,3),(3,4),
    (0,5),(5,6),(6,7),(7,8),
    (5,9),(9,10),(10,11),(11,12),
    (9,13),(13,14),(14,15),(15,16),
    (13,17),(17,18),(18,19),(19,20),
    (0,17)
]

# Webcam
cap = cv2.VideoCapture(0, cv2.CAP_AVFOUNDATION)

while cap.isOpened():

    success, frame = cap.read()
    if not success:
        break

    #calls on the model 
    results = model(frame, verbose=True)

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

                frame_count += 1

                if current_label != "None" and frame_count % 4 == 0:
                    data.append(landmark_vector)
                    labels.append(current_label)

            # Draw landmarks
            for x, y in keypoints:
                cv2.circle(frame, (int(x), int(y)), 5, (0,255,0), -1)

            # Draw hand skeleton
            for s, e in HAND_CONNECTIONS:
                cv2.line(frame,
                    (int(keypoints[s][0]), int(keypoints[s][1])),
                    (int(keypoints[e][0]), int(keypoints[e][1])),
                    (255,0,0), 2)

    #Recording label
    cv2.putText(frame, f"Recording: {current_label}", (10,40), cv2.FONT_HERSHEY_SIMPLEX, 1, (255,0,0), 2)

    cv2.imshow("Hand Gesture Recorder", frame)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('a'): current_label = "Open_Palm"
    elif key == ord('b'): current_label = "Closed_Fist"
    elif key == ord('c'): current_label = "Index_Finger"
    elif key == ord('d'): current_label = "Middle_Finger"
    elif key == ord('e'): current_label = "Ring_Finger"
    elif key == ord('f'): current_label = "Pinky_Finger"
    elif key == ord('g'): current_label = "Thumb_Shift"
    elif key == ord('h'): current_label = "Shift_Index_Finger"
    elif key == ord('i'): current_label = "Shift_Middle_Finger"
    elif key == ord('j'): current_label = "Shift_Ring_Finger"
    elif key == ord('k'): current_label = "Shift_Pinky_Finger"
    elif key == ord('l'): current_label = "Test"
    elif key == ord('n'): current_label = "None"
    elif key == 27: break

cap.release()
cv2.destroyAllWindows()

# Save data
X = np.array(data)
y = np.array(labels)

print(f"New samples collected: {len(X)}")

if len(X) == 0:
    print("No new data recorded.")
    exit()

# keeps column order
feature_names = [f"f{i}" for i in range(EXPECTED_FEATURES)]

new_df = pd.DataFrame(X, columns=feature_names)
new_df["label"] = y

file_path = "gesture_dataset.csv"

if os.path.exists(file_path):

    existing_df = pd.read_csv(file_path)

    existing_df = existing_df.reindex(columns=new_df.columns)

    combined_df = pd.concat([existing_df, new_df], ignore_index=True)

    combined_df.to_csv(file_path, index=False)

    print(f"Added {len(new_df)} samples.")
    print(f"Total dataset size: {len(combined_df)}")

else:

    new_df.to_csv(file_path, index=False)

    print("New dataset created.")