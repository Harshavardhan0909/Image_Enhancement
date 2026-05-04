import cv2

def denoise_image(img):
    # Fast and effective for RGB images
    return cv2.fastNlMeansDenoisingColored(img, None, 10, 10, 7, 21)