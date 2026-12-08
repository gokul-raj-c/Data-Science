import cv2
import numpy as np
import sklearn

print("OpenCV:", cv2.__version__)
print("NumPy:", np.__version__)
print("Scikit-learn:", sklearn.__version__)

print("HOG available:", hasattr(cv2, "HOGDescriptor"))