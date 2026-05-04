import cv2

def resize_image(img, size=256):
    return cv2.resize(img, (size, size))