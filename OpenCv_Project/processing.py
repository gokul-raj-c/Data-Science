
import cv2
import os
import numpy as np

# =====================================
# CONFIGURATION
# =====================================

RAW_PATH = "dataset"
PROCESSED_PATH = "dataset_processed"

CATEGORIES = ["phone", "bottle", "book"]

IMG_SIZE = 128


# =====================================
# IMAGE PREPROCESSING FUNCTION
# =====================================

def preprocess_image(image):

    # 1. Convert BGR to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # 2. Get original dimensions
    height, width = gray.shape

    # 3. Calculate resize ratio
    scale = min(
        IMG_SIZE / width,
        IMG_SIZE / height
    )

    new_width = int(width * scale)
    new_height = int(height * scale)

    # 4. Resize while preserving aspect ratio
    resized = cv2.resize(
        gray,
        (new_width, new_height),
        interpolation=cv2.INTER_AREA
    )

    # 5. Create a black 128x128 canvas
    canvas = np.zeros(
        (IMG_SIZE, IMG_SIZE),
        dtype=np.uint8
    )

    # 6. Calculate center position
    x_offset = (IMG_SIZE - new_width) // 2
    y_offset = (IMG_SIZE - new_height) // 2

    # 7. Place resized image on canvas
    canvas[
        y_offset:y_offset + new_height,
        x_offset:x_offset + new_width
    ] = resized

    return canvas


# =====================================
# PROCESS DATASET
# =====================================

total_images = 0

for category in CATEGORIES:

    input_folder = os.path.join(
        RAW_PATH, category
    )

    output_folder = os.path.join(
        PROCESSED_PATH, category
    )

    os.makedirs(output_folder, exist_ok=True)

    print(f"\nProcessing: {category}")

    for filename in os.listdir(input_folder):

        if not filename.lower().endswith(
            (".jpg", ".jpeg", ".png")
        ):
            continue

        image_path = os.path.join(
            input_folder, filename
        )

        image = cv2.imread(image_path)

        if image is None:
            print("Unable to read:", filename)
            continue

        processed = preprocess_image(image)

        output_path = os.path.join(
            output_folder, filename
        )

        cv2.imwrite(output_path, processed)

        total_images += 1

    print(f"Completed: {category}")


print("\n----------------------------")
print("PREPROCESSING COMPLETED")
print("Total processed images:", total_images)
print("----------------------------")
