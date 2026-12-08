
import cv2
import os
import numpy as np

# =====================================
# CONFIGURATION
# =====================================

DATASET_PATH = "dataset_processed"

CATEGORIES = ["phone", "bottle", "book"]

IMG_SIZE = 128


# =====================================
# INITIALIZE HOG
# =====================================

hog = cv2.HOGDescriptor(
    (128, 128),  # Window size
    (16, 16),    # Block size
    (8, 8),      # Block stride
    (8, 8),      # Cell size
    9            # Orientation bins
)

print("HOG initialized")
print("Descriptor size:", hog.getDescriptorSize())


# =====================================
# EXTRACT FEATURES
# =====================================

features = []
labels = []

for label, category in enumerate(CATEGORIES):

    folder = os.path.join(DATASET_PATH, category)

    print(f"\nProcessing category: {category}")

    for filename in os.listdir(folder):

        if not filename.lower().endswith(
            (".jpg", ".jpeg", ".png")
        ):
            continue

        image_path = os.path.join(folder, filename)

        image = cv2.imread(
            image_path,
            cv2.IMREAD_GRAYSCALE
        )

        if image is None:
            print("Unable to read:", filename)
            continue

        # Ensure correct dimensions
        image = cv2.resize(image, (IMG_SIZE, IMG_SIZE))

        # Extract HOG descriptor
        descriptor = hog.compute(image)

        # Convert to one-dimensional array
        descriptor = descriptor.flatten()

        features.append(descriptor)
        labels.append(label)

    print(f"Completed: {category}")


# =====================================
# CONVERT TO NUMPY ARRAYS
# =====================================

X = np.array(features, dtype=np.float32)
y = np.array(labels, dtype=np.int32)


# =====================================
# SAVE FEATURES
# =====================================

np.savez(
    "hog_features.npz",
    X=X,
    y=y,
    categories=np.array(CATEGORIES)
)


# =====================================
# DISPLAY RESULTS
# =====================================

print("\n-----------------------------")
print("HOG FEATURE EXTRACTION DONE")
print("-----------------------------")

print("Feature matrix shape:", X.shape)
print("Label array shape:", y.shape)

print("Features per image:", X.shape[1])
print("Total images:", X.shape[0])

print("\nClass mapping:")

for i, category in enumerate(CATEGORIES):
    print(f"{i} = {category}")
