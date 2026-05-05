import cv2
import numpy as np

def check_image(path):
    img = cv2.imread(path)
    if img is None:
        return 0.5
    
    # simple heuristic
    mean = np.mean(img)
    
    if mean < 50:
        return 0.4
    elif mean > 200:
        return 0.6
    else:
        return 0.5
