"""
Vesuvius Surface Detection - 数据探索与分析
Day03 任务框架
"""
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
import json


def analyze_dataset(data_dir: str = "data"):
    """
    分析数据集的基本统计信息
    """
    data_path = Path(data_dir)
    
    # 计数
    train_images = list((data_path / "train" / "images").glob("*.png")) if (data_path / "train" / "images").exists() else []
    train_masks = list((data_path / "train" / "masks").glob("*.png")) if (data_path / "train" / "masks").exists() else []
    test_images = list((data_path / "test" / "images").glob("*.png")) if (data_path / "test" / "images").exists() else []
    
    print(f"=== Dataset Statistics ===")
    print(f"Train images: {len(train_images)}")
    print(f"Train masks: {len(train_masks)}")
    print(f"Test images: {len(test_images)}")
    print(f"Train samples: {len(train_images)}")
    
    # 样本分析
    if train_images:
        from PIL import Image
        img = Image.open(train_images[0])
        print(f"\nImage shape: {img.size}")
        print(f"Image mode: {img.mode}")
        
    # 掩码分析
    if train_masks:
        mask = Image.open(train_masks[0])
        mask_array = np.array(mask)
        print(f"Mask shape: {mask_array.shape}")
        print(f"Mask value range: [{mask_array.min()}, {mask_array.max()}]")
        print(f"Positive pixels: {(mask_array > 0).sum()} / {mask_array.size} ({100 * (mask_array > 0).sum() / mask_array.size:.2f}%)")


def visualize_samples(data_dir: str = "data", num_samples: int = 5):
    """
    可视化训练样本
    """
    from PIL import Image
    
    data_path = Path(data_dir)
    train_images = sorted(list((data_path / "train" / "images").glob("*.png")))[:num_samples]
    train_masks = sorted(list((data_path / "train" / "masks").glob("*.png")))[:num_samples]
    
    fig, axs = plt.subplots(num_samples, 2, figsize=(8, 4*num_samples))
    if num_samples == 1:
        axs = axs.reshape(1, -1)
    
    for i, (img_path, mask_path) in enumerate(zip(train_images, train_masks)):
        img = Image.open(img_path)
        mask = Image.open(mask_path)
        
        axs[i, 0].imshow(img)
        axs[i, 0].set_title(f"Image: {img_path.stem}")
        axs[i, 0].axis('off')
        
        axs[i, 1].imshow(mask, cmap='gray')
        axs[i, 1].set_title(f"Mask: {mask_path.stem}")
        axs[i, 1].axis('off')
    
    plt.tight_layout()
    plt.savefig("data_samples.png", dpi=100, bbox_inches='tight')
    print(f"Saved visualization to data_samples.png")


if __name__ == "__main__":
    analyze_dataset()
    # visualize_samples()  # 取消注释以可视化
