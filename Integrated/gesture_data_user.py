import cv2
import time
import numpy as np
import pandas as pd
import os
from ultralytics import YOLO
import glob
 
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

#user csv number 
existing = glob.glob("user*.csv")
if existing:
    numbers = []
    for f in existing:
        name = os.path.splitext(os.path.basename(f))[0] 
        num  = name.replace("user", "")
        if num.isdigit():
            numbers.append(int(num))
    next_number = max(numbers) + 1
else:
    next_number = 1
 
file_path = f"user{next_number}.csv"
print(f"Saving to: {file_path}")
 
# Webcam
cap = cv2.VideoCapture(0, cv2.CAP_AVFOUNDATION)
 
while cap.isOpened():
 
    success, frame = cap.read()
    if not success:
        break
 
    # Calls on the model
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

    cv2.putText(frame, f"Recording: {current_label}", (10,40),  cv2.FONT_HERSHEY_SIMPLEX, 1,   (255,0,0), 2)
    cv2.putText(frame, f"Samples: {len(data)}",        (10,80),  cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,255,0), 2)
 
    cv2.imshow("Hand Gesture Recorder", frame)
 
    key = cv2.waitKey(1) & 0xFF
 
    if   key == ord('a'): current_label = "Open_Palm"
    elif key == ord('b'): current_label = "Closed_Fist"
    elif key == ord('c'): current_label = "Thums_Up"
    elif key == ord('d'): current_label = "Thums_Down"
    elif key == ord('e'): current_label = "var1"
    elif key == ord('f'): current_label = "var2"
    elif key == ord('g'): current_label = "var3"
    elif key == ord('h'): current_label = "Index"
    elif key == ord('i'): current_label = "Middle"
    elif key == ord('j'): current_label = "Ring"
    elif key == ord('k'): current_label = "Pinky"
    elif key == ord('n'): current_label = "None"
    elif key == 27: break  # ESC to quit
 
cap.release()
cv2.destroyAllWindows()
 
X = np.array(data)
y = np.array(labels)
 
print(f"New samples collected: {len(X)}")
 
if len(X) == 0:
    print("No new data recorded.")
    exit()

#add to new file
feature_names = [f"f{i}" for i in range(EXPECTED_FEATURES)]
 
new_df = pd.DataFrame(X, columns=feature_names)
new_df["label"] = y
 
new_df.to_csv(file_path, index=False)
print(f"Saved {len(new_df)} samples to {file_path}")