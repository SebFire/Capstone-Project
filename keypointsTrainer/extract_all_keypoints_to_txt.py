import os
import cv2
import mediapipe as mp

DATA_DIR = "CapstoneProject/data/custom_gestures"
IMAGE_EXTS = {".jpg", ".jpeg", ".png"}

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    static_image_mode=True,
    max_num_hands=1,
    min_detection_confidence=0.5
)

total_images = 0
saved_txt = 0
no_hand = 0

for gesture_name in os.listdir(DATA_DIR):
    gesture_path = os.path.join(DATA_DIR, gesture_name)

    if not os.path.isdir(gesture_path):
        continue

    print(f"\nProcessing folder: {gesture_name}")

    for filename in os.listdir(gesture_path):
        file_path = os.path.join(gesture_path, filename)
        name, ext = os.path.splitext(filename)

        if ext.lower() not in IMAGE_EXTS:
            continue

        total_images += 1

        image = cv2.imread(file_path)
        if image is None:
            print(f"Could not read: {file_path}")
            continue

        rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        results = hands.process(rgb)

        txt_path = os.path.join(gesture_path, f"{name}.txt")

        if results.multi_hand_landmarks:
            hand_landmarks = results.multi_hand_landmarks[0]

            with open(txt_path, "w") as f:
                for lm in hand_landmarks.landmark:
                    f.write(f"{lm.x:.6f} {lm.y:.6f} {lm.z:.6f}\n")

            saved_txt += 1
            print(f"Saved: {txt_path}")
        else:
            open(txt_path, "w").close()
            no_hand += 1
            print(f"No hand found: {file_path}")

hands.close()

print("\nDone.")
print(f"Total images:  {total_images}")
print(f"Saved txt:     {saved_txt}")
print(f"No hand found: {no_hand}")