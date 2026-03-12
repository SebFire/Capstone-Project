from pathlib import Path
import hashlib
import shutil

DATASET_ROOT = Path("data/fingers")
IMG_EXTS = {".jpg", ".jpeg", ".png"}


def file_hash(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()


def main():

    images = []

    for p in DATASET_ROOT.rglob("*"):
        if p.suffix.lower() in IMG_EXTS and "__MACOSX" not in str(p):
            if not p.name.startswith("._"):
                images.append(p)

    hash_map = {}

    for img in images:
        h = file_hash(img)
        hash_map.setdefault(h, []).append(img)

    copied = 0

    for group in hash_map.values():

        if len(group) < 2:
            continue

        txt_source = None

        for img in group:
            txt = img.with_suffix(".txt")
            if txt.exists():
                txt_source = txt
                break

        if txt_source is None:
            continue

        for img in group:
            txt = img.with_suffix(".txt")

            if not txt.exists():
                shutil.copyfile(txt_source, txt)
                copied += 1

    print("Copied labels:", copied)


if __name__ == "__main__":
    main()