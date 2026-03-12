from pathlib import Path
import hashlib
import shutil
import mediapipe as mp

DATASET_ROOT = Path("data/fingers")
MODEL_PATH = Path("keypointsTrainer/models/hand_landmarker.task")
IMG_EXTS = {".jpg", ".jpeg", ".png"}

BaseOptions = mp.tasks.BaseOptions
HandLandmarker = mp.tasks.vision.HandLandmarker
HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
VisionRunningMode = mp.tasks.vision.RunningMode


def clamp(v):
    return max(0.0, min(1.0, v))


def file_hash(path: Path) -> str:
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()


def is_valid_label(txt_path: Path) -> bool:
    if not txt_path.exists():
        return False
    try:
        content = txt_path.read_text().strip()
        if not content:
            return False
        parts = content.split()
        return len(parts) == 68
    except Exception:
        return False


def extract_one_image(landmarker: HandLandmarker, img_path: Path) -> bool:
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
        values.extend([lm.x, lm.y, 2])

    out_path.write_text(" ".join(str(v) for v in values))
    return True


def main():
    if not DATASET_ROOT.exists():
        raise FileNotFoundError(f"Dataset root not found: {DATASET_ROOT}")

    if not MODEL_PATH.exists():
        raise FileNotFoundError(f"Model not found: {MODEL_PATH}")

    img_paths = []
    for p in sorted(DATASET_ROOT.rglob("*")):
        if not p.is_file():
            continue
        if "__MACOSX" in p.parts:
            continue
        if p.name.startswith("._"):
            continue
        if p.suffix.lower() not in IMG_EXTS:
            continue
        img_paths.append(p)

    options = HandLandmarkerOptions(
        base_options=BaseOptions(model_asset_path=str(MODEL_PATH)),
        running_mode=VisionRunningMode.IMAGE,
        num_hands=1,
    )

    total = 0
    reused_duplicate_txt = 0
    extracted_new = 0
    no_hand = 0
    already_valid = 0

    # hash -> txt path for a valid label from an identical image
    hash_to_valid_txt = {}

    # first pass: collect existing valid txt labels
    for img_path in img_paths:
        txt_path = img_path.with_suffix(".txt")
        if is_valid_label(txt_path):
            h = file_hash(img_path)
            hash_to_valid_txt[h] = txt_path

    with HandLandmarker.create_from_options(options) as landmarker:
        for img_path in img_paths:
            total += 1
            txt_path = img_path.with_suffix(".txt")

            if is_valid_label(txt_path):
                already_valid += 1
                continue

            h = file_hash(img_path)

            # if same exact image already has a valid txt elsewhere, copy it
            if h in hash_to_valid_txt and hash_to_valid_txt[h] != txt_path:
                shutil.copyfile(hash_to_valid_txt[h], txt_path)
                reused_duplicate_txt += 1
                continue

            ok = extract_one_image(landmarker, img_path)
            if ok:
                extracted_new += 1
                hash_to_valid_txt[h] = txt_path
            else:
                no_hand += 1

            if total % 200 == 0:
                print(
                    f"Processed {total} | valid {already_valid} | "
                    f"copied dup {reused_duplicate_txt} | "
                    f"new {extracted_new} | no-hand {no_hand}"
                )

    print("\nDone.")
    print(f"Total images:        {total}")
    print(f"Already valid txt:   {already_valid}")
    print(f"Copied duplicate txt:{reused_duplicate_txt}")
    print(f"Newly extracted txt: {extracted_new}")
    print(f"No hand found:       {no_hand}")


if __name__ == "__main__":
    main()