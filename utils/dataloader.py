import os
import cv2
import torch
from torch.utils.data import Dataset
from preprocessing.resize import resize_image
from preprocessing.normalize import normalize_image
from clahe.clahe import apply_clahe

class ImageDataset(Dataset):
    def __init__(self, input_dir, target_dir, size=256):
        self.files = sorted(os.listdir(input_dir))
        self.input_dir = input_dir
        self.target_dir = target_dir
        self.size = size

    def __len__(self):
        return len(self.files)

    def __getitem__(self, idx):
        name = self.files[idx]

        inp = cv2.imread(os.path.join(self.input_dir, name))
        tar = cv2.imread(os.path.join(self.target_dir, name))

        inp = resize_image(inp, self.size)
        tar = resize_image(tar, self.size)

        # APPLY CLAHE (IMPORTANT UPDATE)
        inp = apply_clahe(inp)

        inp = normalize_image(inp)
        tar = normalize_image(tar)

        inp = torch.tensor(inp).permute(2,0,1).float()
        tar = torch.tensor(tar).permute(2,0,1).float()

        return inp, tar, name