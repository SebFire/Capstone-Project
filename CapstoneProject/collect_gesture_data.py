import cv2
import os

gesture = "open_palm"
save_path = f"data/custom_gestures/{gesture}"
os.makedirs(save_path, exist_ok=True)

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Could not open camera")
    exit()

count = len([f for f in os.listdir(save_path) if f.endswith(".jpg")])

while True:
    ret, frame = cap.read()
    if not ret:
        print("Could not read frame")
        break

    cv2.imshow("Camera", frame)
    key = cv2.waitKey(1) & 0xFF

    if key == ord('s'):
        filename = os.path.join(save_path, f"{gesture}_{count}.jpg")
        cv2.imwrite(filename, frame)
        print("Saved:", filename)
        count += 1

    elif key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()