# Image Enhancement using CLAHE + Deep Learning (CNN)

## 📌 Overview
This project enhances low-light images using a hybrid pipeline:
CLAHE (Contrast Limited Adaptive Histogram Equalization) + CNN.

## 🧠 Pipeline
Input → Preprocessing → CLAHE → CNN → Post-processing → Enhanced Output

## 📂 Dataset (LOL)
- our485 → training
- eval15 → testing
- low → input
- high → target

## ▶️ How to Run
1. Install dependencies:
   pip install torch torchvision opencv-python matplotlib

2. Organize dataset:
   dataset/train/input
   dataset/train/target
   dataset/test/input
   dataset/test/target

3. Run:
   python main.py

## 📊 Evaluation Metrics
- PSNR (Peak Signal-to-Noise Ratio)
- SSIM (Structural Similarity)
- MSE (Mean Squared Error)

## 🎯 Expected Results
- PSNR: 28–32 dB
- SSIM: 0.85–0.95

## 🚀 Future Improvements
- Replace CNN with U-Net
- Add Attention Mechanism
- Use advanced SSIM (skimage)
- Add result comparison graphs

## 📌 Author
Korlepara Harshavardhan
