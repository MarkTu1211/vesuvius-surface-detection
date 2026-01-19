from pathlib import Path
from typing import Optional, Tuple

from PIL import Image
import torch
from torch.utils.data import Dataset
import torchvision.transforms as T


class SimpleSegDataset(Dataset):
    def __init__(self, root: str | Path, split: str = "train", image_suffix: str = ".png", mask_suffix: str = "_mask.png", image_dir: str = "images", mask_dir: str = "masks", size: Optional[Tuple[int, int]] = (256, 256)):
        self.root = Path(root)
        self.split = split
        self.image_dir = self.root / split / image_dir
        self.mask_dir = self.root / split / mask_dir
        self.image_suffix = image_suffix
        self.mask_suffix = mask_suffix
        self.size = size

        self.image_paths = sorted([p for p in self.image_dir.glob(f"*{self.image_suffix}")])
        if split != "test":
            self.mask_paths = [self.mask_dir / (p.stem + self.mask_suffix) for p in self.image_paths]
        else:
            self.mask_paths = [None] * len(self.image_paths)

        self.img_tf = T.Compose([
            T.Resize(size) if size else T.Lambda(lambda x: x),
            T.ToTensor(),
        ])
        self.mask_tf = T.Compose([
            T.Resize(size, interpolation=T.InterpolationMode.NEAREST) if size else T.Lambda(lambda x: x),
            T.ToTensor(),
        ])

    def __len__(self):
        return len(self.image_paths)

    def __getitem__(self, idx):
        img_path = self.image_paths[idx]
        img = Image.open(img_path).convert("RGB")
        img_t = self.img_tf(img)

        if self.split == "test":
            return {"image": img_t, "id": img_path.stem}

        mask_path = self.mask_paths[idx]
        mask = Image.open(mask_path).convert("L")
        mask_t = self.mask_tf(mask)
        mask_t = (mask_t > 0.5).float()
        return {"image": img_t, "mask": mask_t, "id": img_path.stem}
