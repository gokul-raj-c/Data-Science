
import cv2
import numpy as np
import joblib
import time

from skimage.feature import hog

# ==========================================
# CONFIGURATION
# ==========================================

MODEL_PATH = "models/hog_svm_model.pkl"

IMG_SIZE = 128
STRIDE = 32

PYRAMID_SCALES = [1.0, 0.8, 0.64]

WINDOW_SIZES = [
    (128, 128),
    (160, 128),
    (128, 160),
    (192, 128),
    (128, 192)
]

# Experimental SVM score thresholds.
# These are decision scores, NOT probabilities.
SCORE_THRESHOLDS = {
    "phone": 0.25,
    "bottle": 0.25,
    "book": 0.25
}

NMS_THRESHOLD = 0.30

# ==========================================
# LOAD MODEL
# ==========================================

print("Loading HOG + SVM model...")

model = joblib.load(MODEL_PATH)

CLASSES = list(model.classes_)

print("Model loaded!")
print("Classes:", CLASSES)

# ==========================================
# HOG FEATURE EXTRACTION
# Must match training configuration
# ==========================================

def extract_hog_features(image):

    gray = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2GRAY
    )

    features = hog(
        gray,
        orientations=9,
        pixels_per_cell=(8, 8),
        cells_per_block=(2, 2),
        block_norm="L2-Hys",
        feature_vector=True
    )

    return features


# ==========================================
# RESIZE WITH PADDING
# Matches training preprocessing
# ==========================================

def resize_with_padding(image):

    h, w = image.shape[:2]

    scale = min(
        IMG_SIZE / w,
        IMG_SIZE / h
    )

    new_w = max(1, int(w * scale))
    new_h = max(1, int(h * scale))

    resized = cv2.resize(
        image,
        (new_w, new_h)
    )

    canvas = np.full(
        (IMG_SIZE, IMG_SIZE, 3),
        255,
        dtype=np.uint8
    )

    x_offset = (IMG_SIZE - new_w) // 2
    y_offset = (IMG_SIZE - new_h) // 2

    canvas[
        y_offset:y_offset + new_h,
        x_offset:x_offset + new_w
    ] = resized

    return canvas


# ==========================================
# NON-MAXIMUM SUPPRESSION
# ==========================================

def calculate_iou(box1, box2):

    x1 = max(box1[0], box2[0])
    y1 = max(box1[1], box2[1])

    x2 = min(box1[2], box2[2])
    y2 = min(box1[3], box2[3])

    intersection = max(0, x2 - x1) * max(0, y2 - y1)

    area1 = (
        (box1[2] - box1[0]) *
        (box1[3] - box1[1])
    )

    area2 = (
        (box2[2] - box2[0]) *
        (box2[3] - box2[1])
    )

    union = area1 + area2 - intersection

    return intersection / union if union > 0 else 0


def non_maximum_suppression(detections):

    final_detections = []

    for class_name in ["phone", "bottle", "book"]:

        class_detections = [
            d for d in detections
            if d["class"] == class_name
        ]

        class_detections.sort(
            key=lambda x: x["score"],
            reverse=True
        )

        while class_detections:

            best = class_detections.pop(0)

            final_detections.append(best)

            remaining = []

            for detection in class_detections:

                iou = calculate_iou(
                    best["box"],
                    detection["box"]
                )

                if iou < NMS_THRESHOLD:
                    remaining.append(detection)

            class_detections = remaining

    return final_detections


# ==========================================
# IMAGE PYRAMID
# ==========================================

def image_pyramid(image):

    for scale in PYRAMID_SCALES:

        if scale == 1.0:
            resized = image.copy()
        else:
            resized = cv2.resize(
                image,
                None,
                fx=scale,
                fy=scale
            )

        yield resized, scale


# ==========================================
# SLIDING WINDOW DETECTOR
# ==========================================

def detect_objects(frame):

    detections = []

    original_h, original_w = frame.shape[:2]

    for pyramid_image, scale in image_pyramid(frame):

        image_h, image_w = pyramid_image.shape[:2]

        for window_w, window_h in WINDOW_SIZES:

            if window_w > image_w or window_h > image_h:
                continue

            for y in range(
                0,
                image_h - window_h + 1,
                STRIDE
            ):

                for x in range(
                    0,
                    image_w - window_w + 1,
                    STRIDE
                ):

                    crop = pyramid_image[
                        y:y + window_h,
                        x:x + window_w
                    ]

                    if crop.size == 0:
                        continue

                    prepared = resize_with_padding(crop)

                    features = extract_hog_features(
                        prepared
                    )

                    scores = model.decision_function(
                        features.reshape(1, -1)
                    )[0]

                    best_index = int(np.argmax(scores))

                    predicted_class = CLASSES[best_index]
                    score = float(scores[best_index])

                    # Ignore background
                    if predicted_class == "background":
                        continue

                    # Apply class-specific decision threshold
                    threshold = SCORE_THRESHOLDS[
                        predicted_class
                    ]

                    if score < threshold:
                        continue

                    # Map pyramid coordinates to original frame
                    x1 = int(x / scale)
                    y1 = int(y / scale)

                    x2 = int((x + window_w) / scale)
                    y2 = int((y + window_h) / scale)

                    x1 = max(0, min(original_w - 1, x1))
                    y1 = max(0, min(original_h - 1, y1))

                    x2 = max(0, min(original_w, x2))
                    y2 = max(0, min(original_h, y2))

                    detections.append({
                        "box": (x1, y1, x2, y2),
                        "class": predicted_class,
                        "score": score
                    })

    return non_maximum_suppression(detections)


# ==========================================
# DRAW DETECTIONS
# ==========================================

def draw_detections(frame, detections):

    for detection in detections:

        x1, y1, x2, y2 = detection["box"]

        class_name = detection["class"]
        score = detection["score"]

        label = f"{class_name}: {score:.2f}"

        cv2.rectangle(
            frame,
            (x1, y1),
            (x2, y2),
            (0, 255, 0),
            2
        )

        cv2.putText(
            frame,
            label,
            (x1, max(20, y1 - 10)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0, 255, 0),
            2
        )

    return frame


# ==========================================
# LIVE WEBCAM
# ==========================================

cap = cv2.VideoCapture(0)

cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

if not cap.isOpened():
    raise RuntimeError("Could not open webcam")

print("\nWebcam started!")
print("Press Q to quit.")

while True:

    ret, frame = cap.read()

    if not ret:
        print("Could not read webcam frame")
        break

    start_time = time.time()

    detections = detect_objects(frame)

    frame = draw_detections(
        frame,
        detections
    )

    elapsed = time.time() - start_time

    fps = 1.0 / max(elapsed, 0.0001)

    cv2.putText(
        frame,
        f"FPS: {fps:.2f}",
        (10, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 0, 255),
        2
    )

    cv2.putText(
        frame,
        f"Detections: {len(detections)}",
        (10, 60),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 0, 0),
        2
    )

    cv2.imshow(
        "Traditional Object Detection - HOG + SVM",
        frame
    )

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()

print("Webcam stopped.")
