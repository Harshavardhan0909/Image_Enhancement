import torch
import cv2
import numpy as np
import os

# Import your modules
from models.cnn_model import SimpleCNN   # change if filename differs
from preprocessing.resize import resize_image
from preprocessing.normalize import normalize_image
from clahe.clahe import apply_clahe
from postprocessing.smoothing import smooth
from postprocessing.sharpening import sharpen

# -----------------------------
# LOAD MODEL
# -----------------------------
model = SimpleCNN()
model.load_state_dict(torch.load("model.pth", map_location="cpu"))
model.eval()

# -----------------------------
# LOAD IMAGE (CHANGE THIS)
# -----------------------------
img_path = "dataset/test/input/1.png"   # 👉 change filename

img = cv2.imread(img_path)

if img is None:
    raise ValueError("Image not found. Check path!")

# -----------------------------
# STEP 1: PREPROCESSING
# -----------------------------
img = resize_image(img, 256)
img = normalize_image(img)

# -----------------------------
# STEP 2: CLAHE
# -----------------------------
img_clahe = apply_clahe((img * 255).astype('uint8'))  # CLAHE needs uint8
img_clahe = img_clahe / 255.0

# -----------------------------
# STEP 3: CNN
# -----------------------------
inp = torch.tensor(img_clahe).permute(2,0,1).unsqueeze(0).float()

with torch.no_grad():
    out = model(inp)

out = out.squeeze().permute(1,2,0).numpy()
out = np.clip(out, 0, 1)

# -----------------------------
# STEP 4: POST-PROCESSING
# -----------------------------
out = (out * 255).astype('uint8')
out = smooth(out)
out = sharpen(out)

# -----------------------------
# STEP 5: SAVE OUTPUT
# -----------------------------
os.makedirs("outputs", exist_ok=True)
cv2.imwrite("outputs/output_single.png", out)

print("✅ Output saved: outputs/output_single.png")