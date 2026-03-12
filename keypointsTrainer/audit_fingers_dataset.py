from pathlib import Path
import hashlib

DATASET_ROOT = Path("data/fingers")
IMG_EXTS = {".jpg", ".jpeg", ".png"}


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


def main():
    if not DATASET_ROOT.exists():
        raise FileNotFoundError(f"Dataset root not found: {DATASET_ROOT}")

    all_images = []
    missing_txt = []
    invalid_txt = []
    hash_map = {}

    for p in sorted(DATASET_ROOT.rglob("*")):
        if not p.is_file():
            continue
        if "__MACOSX" in p.parts:
            continue
        if p.name.startswith("._"):
            continue
        if p.suffix.lower() not in IMG_EXTS:
            continue

        all_images.append(p)
        txt_path = p.with_suffix(".txt")

        if not txt_path.exists():
            missing_txt.append(p)
        elif not is_valid_label(txt_path):
            invalid_txt.append(p)

        h = file_hash(p)
        hash_map.setdefault(h, []).append(p)

    duplicate_groups = [paths for paths in hash_map.values() if len(paths) > 1]

    print(f"Total real images: {len(all_images)}")
    print(f"Missing txt: {len(missing_txt)}")
    print(f"Invalid txt: {len(invalid_txt)}")
    print(f"Duplicate image groups: {len(duplicate_groups)}")

    if missing_txt:
        print("\nImages missing txt:")
        for p in missing_txt[:50]:
            print(p)
        if len(missing_txt) > 50:
            print(f"... and {len(missing_txt) - 50} more")

    if invalid_txt:
        print("\nImages with invalid txt:")
        for p in invalid_txt[:50]:
            print(p)
        if len(invalid_txt) > 50:
            print(f"... and {len(invalid_txt) - 50} more")

    if duplicate_groups:
        print("\nSample duplicate groups:")
        for group in duplicate_groups[:10]:
            print("----")
            for p in group:
                print(p)


if __name__ == "__main__":
    main()