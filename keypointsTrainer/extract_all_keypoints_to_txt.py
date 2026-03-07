from pathlib import Path
import mediapipe as mp

# Change if needed
DATASET_ROOT = Path("data/fingers")   # scans all subfolders
MODEL_PATH = Path("keypointsTrainer/models/hand_landmarker.task")

# Image extensions to process
IMG_EXTS = {".jpg", ".jpeg", ".png"}

BaseOptions = mp.tasks.BaseOptions
HandLandmarker = mp.tasks.vision.HandLandmarker
HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
VisionRunningMode = mp.tasks.vision.RunningMode


def clamp(v):
    return max(0.0, min(1.0, v))


def extract_one_image(landmarker: HandLandmarker, img_path: Path) -> bool:
    """
    Writes img_path.with_suffix('.txt') in format:
    0 x_center y_center x_width y_width x0 y0 v0 x1 y1 v1 ... x20 y20 v20

    Returns True if saved, False if no hand detected.
    """
    out_path = img_path.with_suffix(".txt")

    image = mp.Image.create_from_file(str(img_path))
    result = landmarker.detect(image)

    if not result.hand_landmarks:
        return False

    landmarks = result.hand_landmarks[0]

    xs = [lm.x for lm in landmarks]
    ys = [lm.y for lm in landmarks]

    min_x, max_x = min(xs), max(xs)
    min_y, max_y = min(ys), max(ys)

    x_center = clamp((min_x + max_x) / 2)
    y_center = clamp((min_y + max_y) / 2)

    x_width = clamp((max_x - min_x + 0.05) * 1.1)
    y_width = clamp((max_y - min_y + 0.05) * 1.1)

    values = [0, x_center, y_center, x_width, y_width]

    for lm in landmarks:
        values.extend([lm.x, lm.y, 2])   # 2 = visible

    with open(out_path, "w") as f:
        f.write(" ".join(str(v) for v in values))

    return True


def main():
    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            f"Model not found: {MODEL_PATH}\n"
            "Put hand_landmarker.task in keypointsTrainer/models/"
        )

    if not DATASET_ROOT.exists():
        raise FileNotFoundError(f"Dataset root not found: {DATASET_ROOT}")

    options = HandLandmarkerOptions(
        base_options=BaseOptions(model_asset_path=str(MODEL_PATH)),
        running_mode=VisionRunningMode.IMAGE,
        num_hands=1,
    )

    total_imgs = 0
    saved = 0
    no_hand = 0
    skipped = 0

    img_paths = []
    for p in DATASET_ROOT.rglob("*"):
        if p.is_file() and p.suffix.lower() in IMG_EXTS:
            if "__MACOSX" in p.parts:
                continue
            img_paths.append(p)

    img_paths.sort()

    with HandLandmarker.create_from_options(options) as landmarker:
        for img_path in img_paths:
            total_imgs += 1
            out_path = img_path.with_suffix(".txt")

            # skip if txt already exists and has content
            if out_path.exists() and out_path.stat().st_size > 0:
                skipped += 1
                continue

            try:
                ok = extract_one_image(landmarker, img_path)
                if ok:
                    saved += 1
                else:
                    no_hand += 1
            except Exception as e:
                print(f"Error on {img_path}: {e}")

            if total_imgs % 200 == 0:
                print(
                    f"Processed {total_imgs} | saved {saved} | "
                    f"skipped {skipped} | no-hand {no_hand}"
                )

    print("\nDone.")
    print(f"Total images:  {total_imgs}")
    print(f"Saved txt:     {saved}")
    print(f"Skipped txt:   {skipped}")
    print(f"No hand found: {no_hand}")


if __name__ == "__main__":
    main()