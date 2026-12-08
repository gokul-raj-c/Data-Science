
import cv2
import numpy as np
import joblib

# =====================================
# LOAD TRAINED MODEL
# =====================================

MODEL_PATH = "models/hog_svm_model.pkl"
CLASS_PATH = "models/class_names.npy"

svm_model = joblib.load(MODEL_PATH)
class_names = np.load(CLASS_PATH, allow_pickle=True)

print("Model loaded successfully!")
print("Classes:", class_names)


# =====================================
# INITIALIZE HOG
# =====================================

hog = cv2.HOGDescriptor(
    (128, 128),
    (16, 16),
    (8, 8),
    (8, 8),
    9
)

print("HOG initialized!")


# =====================================
# OPEN WEBCAM
# =====================================

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Cannot access webcam!")
    exit()


# =====================================
# REAL-TIME RECOGNITION
# =====================================

while True:

    ret, frame = cap.read()

    if not ret:
        break

    height, width = frame.shape[:2]

    # Define central ROI
    roi_size = 300

    x1 = (width - roi_size) // 2
    y1 = (height - roi_size) // 2

    x2 = x1 + roi_size
    y2 = y1 + roi_size

    # Extract ROI
    roi = frame[y1:y2, x1:x2]

    # Preprocessing
    gray = cv2.cvtColor(
        roi,
        cv2.COLOR_BGR2GRAY
    )

    resized = cv2.resize(
        gray,
        (128, 128)
    )

    # HOG feature extraction
    features = hog.compute(resized)

    features = features.reshape(1, -1)

    # SVM prediction
    prediction = svm_model.predict(features)[0]

    predicted_class = class_names[prediction]

    # Decision score (not a probability)
    scores = svm_model.decision_function(features)
    confidence = np.max(scores)

    # Draw ROI
    cv2.rectangle(
        frame,
        (x1, y1),
        (x2, y2),
        (0, 255, 0),
        2
    )

    # Display prediction
    cv2.putText(
        frame,
        f"Object: {predicted_class}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.9,
        (0, 255, 0),
        2
    )

    cv2.putText(
        frame,
        f"Decision score: {confidence:.2f}",
        (20, 75),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (255, 255, 255),
        2
    )

    cv2.imshow(
        "HOG + SVM Object Recognition",
        frame
    )

    # Press Q to exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


cap.release()
cv2.destroyAllWindows()
