
import cv2
import os
from datetime import datetime

# =====================================
# CONFIGURATION
# =====================================

DATASET_PATH = "dataset"

CATEGORIES = {
    "1": "phone",
    "2": "bottle",
    "3": "book"
}

TARGET_IMAGES = 50
CAMERA_INDEX = 0


# =====================================
# SELECT OBJECT CATEGORY
# =====================================

print("\nCUSTOM OBJECT DATASET COLLECTION")
print("--------------------------------")

for key, category in CATEGORIES.items():
    print(f"{key}. {category.capitalize()}")

choice = input("\nSelect category (1-3): ").strip()

if choice not in CATEGORIES:
    print("Invalid selection!")
    exit()

category = CATEGORIES[choice]


# =====================================
# CREATE DATASET DIRECTORY
# =====================================

folder_path = os.path.join(DATASET_PATH, category)

os.makedirs(folder_path, exist_ok=True)

# Count existing images
existing_images = [
    file for file in os.listdir(folder_path)
    if file.lower().endswith((".jpg", ".jpeg", ".png"))
]

count = len(existing_images)

if count >= TARGET_IMAGES:
    print(f"\nTarget already completed: {count}/{TARGET_IMAGES}")
    exit()


# =====================================
# OPEN WEBCAM
# =====================================

cap = cv2.VideoCapture(CAMERA_INDEX)

if not cap.isOpened():
    print("Error: Cannot access webcam!")
    exit()

print(f"\nCollecting images for: {category}")
print(f"Progress: {count}/{TARGET_IMAGES}")
print("\nControls:")
print("SPACE - Capture image")
print("Q     - Quit collection")


# =====================================
# WEBCAM CAPTURE LOOP
# =====================================

while count < TARGET_IMAGES:

    ret, frame = cap.read()

    if not ret:
        print("Error reading webcam frame!")
        break

    # Display category
    cv2.putText(
        frame,
        f"Category: {category.upper()}",
        (20, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 255, 0),
        2
    )

    # Display progress
    cv2.putText(
        frame,
        f"Images: {count}/{TARGET_IMAGES}",
        (20, 65),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 255, 0),
        2
    )

    # Display instructions
    cv2.putText(
        frame,
        "SPACE: Capture | Q: Quit",
        (20, frame.shape[0] - 20),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (255, 255, 255),
        2
    )

    cv2.imshow("Dataset Collection", frame)

    key = cv2.waitKey(1) & 0xFF

    # Capture image
    if key == ord(' '):

        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M%S_%f"
        )

        filename = f"{category}_{timestamp}.jpg"

        filepath = os.path.join(
            folder_path,
            filename
        )

        success = cv2.imwrite(filepath, frame)

        if success:
            count += 1
            print(f"Captured: {count}/{TARGET_IMAGES}")

    # Exit collection
    elif key == ord('q'):
        print("\nCollection stopped by user.")
        break


# =====================================
# RELEASE RESOURCES
# =====================================

cap.release()
cv2.destroyAllWindows()


# =====================================
# FINAL SUMMARY
# =====================================

print("\nDATASET COLLECTION SUMMARY")
print("---------------------------")
print(f"Category: {category}")
print(f"Images collected: {count}/{TARGET_IMAGES}")
print(f"Saved location: {folder_path}")

print("\nCollection session completed!")
