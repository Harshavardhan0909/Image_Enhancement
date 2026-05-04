import torch
import cv2
import os
import numpy as np
from models.cnn_model import SimpleCNN
from evaluation.metrics import psnr, ssim, mse
from clahe.clahe import apply_clahe


def test(config):
    os.makedirs(config['output_dir'], exist_ok=True)

    model = SimpleCNN()
    model.load_state_dict(torch.load("model.pth"))
    model.eval()

    psnr_list, ssim_list, mse_list = [], [], []

    for img_name in os.listdir(config['test_dir']+'/input'):
        inp_path = os.path.join(config['test_dir'], 'input', img_name)
        tar_path = os.path.join(config['test_dir'], 'target', img_name)

        img = cv2.imread(inp_path)
        target = cv2.imread(tar_path)

        img = cv2.resize(img, (256,256))
        target = cv2.resize(target, (256,256))

        # APPLY CLAHE BEFORE MODEL
        img = apply_clahe(img)

        img = img / 255.0
        target = target / 255.0

        inp = torch.tensor(img).permute(2,0,1).unsqueeze(0).float()
        out = model(inp).detach().squeeze().permute(1,2,0).numpy()

        out = np.clip(out, 0, 1)

        psnr_list.append(psnr(out, target))
        ssim_list.append(ssim(out, target))
        mse_list.append(mse(out, target))

        cv2.imwrite(os.path.join(config['output_dir'], img_name), (out*255).astype('uint8'))

    print("\n===== FINAL RESULTS =====")
    print(f"Average PSNR: {np.mean(psnr_list):.2f}")
    print(f"Average SSIM: {np.mean(ssim_list):.4f}")
    print(f"Average MSE : {np.mean(mse_list):.6f}")
