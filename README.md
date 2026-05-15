# 🌙 Low-Light Image Enhancement using CLAHE + Deep Learning (CNN)

<p align="left">

<img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />

<img src="https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white" />

<img src="https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white" />

<img src="https://img.shields.io/badge/Deep%20Learning-8A2BE2?style=for-the-badge&logo=pytorch&logoColor=white" />

<img src="https://img.shields.io/badge/CNN-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white" />

<img src="https://img.shields.io/badge/Image%20Processing-0A66C2?style=for-the-badge&logo=adobephotoshop&logoColor=white" />

<img src="https://img.shields.io/badge/Computer%20Vision-102230?style=for-the-badge&logo=openai&logoColor=white" />

</p>

---

# 📌 Overview

This project focuses on enhancing low-light images using a hybrid image enhancement pipeline that combines:

- 🎨 **CLAHE (Contrast Limited Adaptive Histogram Equalization)**
- 🧠 **Convolutional Neural Networks (CNNs)**

The objective is to improve image brightness, contrast, and visual quality while preserving important image details.

---

# 🚀 Project Pipeline

```text
Input Image
      ↓
Preprocessing
      ↓
CLAHE Enhancement
      ↓
CNN-based Refinement
      ↓
Post-processing
      ↓
Enhanced Output Image
```

---

# 🧠 Key Features

- 🌙 Low-light image enhancement
- 🎨 Contrast improvement using CLAHE
- 🧠 Deep learning-based image refinement
- 📊 Quantitative evaluation using PSNR & SSIM
- ⚡ End-to-end enhancement pipeline
- 📈 Improved visual quality and clarity

---

# 📂 Dataset

## 📌 LOL Dataset (Low-Light Dataset)

The project uses the LOL dataset containing paired low-light and normal-light images.

### Dataset Structure

```bash
dataset/
│
├── train/
│   ├── input/
│   └── target/
│
├── test/
│   ├── input/
│   └── target/
```

### Dataset Components
- `our485` → Training Images
- `eval15` → Testing Images
- `low` → Low-light input images
- `high` → Ground truth enhanced images

---

# 🛠️ Tech Stack

## 👨‍💻 Programming Language
- Python

## 🤖 Deep Learning
- PyTorch
- CNN

## 📚 Libraries
- OpenCV
- TorchVision
- NumPy
- Matplotlib

---

# ⚙️ Installation

## 📥 Clone Repository

```bash
git clone https://github.com/Harshavardhan0909/Image_Enhancement.git
```

## 📂 Navigate to Project Directory

```bash
cd Image_Enhancement
```

## 📦 Install Dependencies

```bash
pip install torch torchvision opencv-python matplotlib numpy
```

---

# ▶️ How to Run

## 🚀 Execute the Project

```bash
python main.py
```

---

# 📊 Evaluation Metrics

The enhanced images are evaluated using:

## 📈 Metrics Used
- PSNR (Peak Signal-to-Noise Ratio)
- SSIM (Structural Similarity Index)
- MSE (Mean Squared Error)

---

# 🎯 Expected Results

| Metric | Expected Range |
|--------|----------------|
| PSNR | 28–32 dB |
| SSIM | 0.85–0.95 |
| MSE | Low Error Values |

---

# 📸 Sample Outputs

- 🌙 Low-Light Input Images
- ✨ Enhanced Output Images
- 📊 CLAHE vs CNN Comparison
- 📈 Metric Evaluation Graphs

---

# 📚 Learning Outcomes

This project helped in understanding:

- Computer Vision Fundamentals
- Image Enhancement Techniques
- Deep Learning for Image Processing
- CNN-based Image Restoration
- Evaluation Metrics (PSNR & SSIM)
- Hybrid Image Processing Pipelines

---

# 🚀 Future Improvements

- 🧠 Replace CNN with U-Net Architecture
- 🎯 Add Attention Mechanisms
- 📊 Advanced SSIM Evaluation using skimage
- 📈 Add Performance Comparison Graphs
- ⚡ Real-time Low-Light Video Enhancement
- 🌐 Deploy as a Web Application

---

# 📂 Project Structure

```bash
Image_Enhancement/
│
├── dataset/
├── models/
├── preprocessing/
├── outputs/
├── evaluation/
├── main.py
├── requirements.txt
└── README.md
```

---

# 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create your feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

---

# 📄 License

This project is licensed under the MIT License.

---

# 👨‍💻 Author

## Harshavardhan Korlepara

- 🔗 GitHub: https://github.com/Harshavardhan0909
- 💼 LinkedIn: https://linkedin.com/in/k-harshavardhan
- 📩 Email: harshakorlepara04@gmail.com

---

# ⭐ Support

If you found this project helpful, consider giving it a ⭐ on GitHub!

---

<div align="center">

### 🌙 Enhancing Low-Light Images with Computer Vision & Deep Learning

</div>
