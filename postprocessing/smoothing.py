import cv2

def smooth(img):
    # Gentle smoothing to reduce artifacts
    return cv2.GaussianBlur(img, (3, 3), 0)