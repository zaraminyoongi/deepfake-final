import os
import random
import shutil

SOURCE_DIR = "dataset/train"
TARGET_DIR = "dataset/train_small"

CLASSES = ["REAL", "FAKE"]
LIMIT = 4000

os.makedirs(TARGET_DIR, exist_ok=True)

for cls in CLASSES:
    source_path = os.path.join(SOURCE_DIR, cls)
    target_path = os.path.join(TARGET_DIR, cls)

    os.makedirs(target_path, exist_ok=True)

    images = os.listdir(source_path)
    selected_images = random.sample(images, LIMIT)

    for img in selected_images:
        shutil.copy(
            os.path.join(source_path, img),
            os.path.join(target_path, img)
        )

print("Done.")
