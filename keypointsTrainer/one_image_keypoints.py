from pathlib import Path
import mediapipe as mp

# Input image
IMAGE_PATH = Path("data/fingers/1/440.jpg")

# Output txt
OUT_PATH = IMAGE_PATH.with_suffix(".txt")

# Model file
MODEL_PATH = Path("keypointsTrainer/models/hand_landmarker.task")

BaseOptions = mp.tasks.BaseOptions
HandLandmarker = mp.tasks.vision.HandLandmarker
HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
VisionRunningMode = mp.tasks.vision.RunningMode


def clamp(v):
    return max(0.0, min(1.0, v))


if not IMAGE_PATH.exists():
    raise FileNotFoundError(f"Image not found: {IMAGE_PATH}")

if not MODEL_PATH.exists():
    raise FileNotFoundError(
        f"Model not found: {MODEL_PATH}\n"
        "Put hand_landmarker.task in keypointsTrainer/models/"
    )

options = HandLandmarkerOptions(
    base_options=BaseOptions(model_asset_path=str(MODEL_PATH)),
    running_mode=VisionRunningMode.IMAGE,
    num_hands=1
)

image = mp.Image.create_from_file(str(IMAGE_PATH))

with HandLandmarker.create_from_options(options) as landmarker:
    result = landmarker.detect(image)

if not result.hand_landmarks:
    print("No hand detected. No txt created.")
else:
    landmarks = result.hand_landmarks[0]  # 21 points

    xs = [lm.x for lm in landmarks]
    ys = [lm.y for lm in landmarks]

    min_x, max_x = min(xs), max(xs)
    min_y, max_y = min(ys), max(ys)

    # bounding box center
    x_center = clamp((min_x + max_x) / 2)
    y_center = clamp((min_y + max_y) / 2)

    # padded bounding box size
    x_width = clamp((max_x - min_x + 0.05) * 1.1)
    y_width = clamp((max_y - min_y + 0.05) * 1.1)

    values = [0, x_center, y_center, x_width, y_width]

    # add 21 keypoints
    for lm in landmarks:
        values.extend([lm.x, lm.y, 2])  # 2 = visible

    with open(OUT_PATH, "w") as f:
        f.write(" ".join(str(v) for v in values))

    print(f"Saved 440 in new format to: {OUT_PATH}")