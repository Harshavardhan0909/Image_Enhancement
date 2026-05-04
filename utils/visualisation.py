import matplotlib.pyplot as plt
import cv2


def show_image(img, title="Image"):
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    plt.figure(figsize=(5,5))
    plt.imshow(img_rgb)
    plt.title(title)
    plt.axis('off')
    plt.show()


def compare_images(img1, img2, img3, titles=("Input","CLAHE","Output")):
    imgs = [img1, img2, img3]
    plt.figure(figsize=(12,4))
    for i, im in enumerate(imgs):
        plt.subplot(1,3,i+1)
        im_rgb = cv2.cvtColor(im, cv2.COLOR_BGR2RGB)
        plt.imshow(im_rgb)
        plt.title(titles[i])
        plt.axis('off')
    plt.tight_layout()
    plt.show()