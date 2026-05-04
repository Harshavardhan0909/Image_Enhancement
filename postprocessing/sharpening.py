import cv2
import numpy as np

def sharpen(img):
    # Unsharp masking
    blur = cv2.GaussianBlur(img, (0, 0), sigmaX=1.0, sigmaY=1.0)
    sharpened = cv2.addWeighted(img, 1.5, blur, -0.5, 0)
    return sharpened