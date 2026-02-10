import cv2
import time
import numpy as np
import pandas as pd
import mediapipe as mp
from mediapipe.tasks.python import vision
from mediapipe.tasks import python
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from sklearn.utils import shuffle
import joblib
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay
import matplotlib.pyplot as plt


# MediaPipe setup
BaseOptions = python.BaseOptions
HandLandmarker = vision.HandLandmarker
HandLandmarkerOptions = vision.HandLandmarkerOptions
VisionRunningMode = vision.RunningMode

latest_result = None
data = []
labels = []

current_label = "None"
frame_count = 0

HAND_CONNECTIONS = [
    (0,1),(1,2),(2,3),(3,4), #thumb
    (0,5),(5,6),(6,7),(7,8), #index
    (5,9),(9,10),(10,11),(11,12), #middle
    (9,13),(13,14),(14,15),(15,16), #ring
    (13,17),(17,18),(18,19),(19,20), #pinky
    (0,17) #palm edge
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

#start live capture
cap = cv2.VideoCapture(0)

with HandLandmarker.create_from_options(options) as landmarker:
    while cap.isOpened():
        success, frame = cap.read()
        if not success:
            break

        #changes color structure. Needed to work with medipipe
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)

        timestamp_ms = int(time.time() * 1000)
        landmarker.detect_async(mp_image, timestamp_ms)

        if latest_result and latest_result.hand_landmarks:
            h, w, _ = frame.shape

            for hand_landmarks in latest_result.hand_landmarks:
                landmark_vector = []

                # Normalize landmarks relative to wrist
                wrist = hand_landmarks[0]
                for lm in hand_landmarks:
                    landmark_vector.extend([
                        lm.x - wrist.x,
                        lm.y - wrist.y,
                        lm.z - wrist.z
                    ])

                frame_count += 1

                # Record every 3 frames
                if current_label != "None" and frame_count % 3 == 0:
                    data.append(landmark_vector)
                    labels.append(current_label)

                # Draw landmarks
                for lm in hand_landmarks:
                    x_px = int(lm.x * w)
                    y_px = int(lm.y * h)
                    cv2.circle(frame, (x_px, y_px), 5, (0,255,0), -1)

                for start_idx, end_idx in HAND_CONNECTIONS:
                    cv2.line(frame,
                             (int(hand_landmarks[start_idx].x * w), int(hand_landmarks[start_idx].y * h)),
                             (int(hand_landmarks[end_idx].x * w), int(hand_landmarks[end_idx].y * h)),
                             (255,0,0), 2)

        # Display label
        cv2.putText(frame, f"Recording Label: {current_label}",(0,50), cv2.FONT_HERSHEY_SIMPLEX,1,(255,0,0),1,cv2.LINE_AA)

        cv2.imshow("Hand Gesture Recorder", frame)

        key = cv2.waitKey(1) & 0xFF
        if key == ord('a'): current_label = "Open_Palm"
        elif key == ord('b'): current_label = "Closed_Fist"
        elif key == ord('c'): current_label = "Thumb_Up"
        elif key == ord('d'): current_label = "Thumb_Down"
        elif key == ord('e'): current_label = "Victory"
        elif key == ord('f'): current_label = "ILoveYou"
        elif key == ord('g'): current_label = "Point_Up"
        elif key == ord('h'): current_label = "Point_Down"
        elif key == ord('n'): current_label = "None"
        elif key == 27: break  # ESC

cap.release()
cv2.destroyAllWindows()

X = np.array(data)
y = np.array(labels)

print(f"Collected samples: {len(X)}")

#save data into dataset 
df = pd.DataFrame(X)
df['label'] = y
df.to_csv("gesture_dataset.csv", index=False)
print("Dataset saved to gesture_dataset.csv")

#Random Forest 
X, y = shuffle(X, y, random_state=42)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

random_forest = RandomForestClassifier(n_estimators=100,random_state=42, n_jobs = -1, verbose=1, )

random_forest.fit(X_train, y_train)

y_pred = random_forest.predict(X_test)
print("Model Accuracy:", accuracy_score(y_test, y_pred))
cm = confusion_matrix(y_test, y_pred, labels=random_forest.classes_)

disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=random_forest.classes_)
disp.plot(xticks_rotation=45)

plt.title("Gesture Recognition Confusion Matrix")
plt.show()

# Save model
joblib.dump(random_forest, "gesture_random_forest.pkl")
print("Model saved as gesture_random_forest.pkl")
