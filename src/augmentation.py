"""
Vesuvius Surface Detection - 数据增强
使用 albumentations 库实现高效的图像增强
"""
import albumentations as A
from albumentations.pytorch import ToTensorV2


def get_train_transforms(size: int = 256) -> A.Compose:
    """
    训练时的增强管道（强增强）
    """
    return A.Compose([
        A.Resize(size, size),
        A.HorizontalFlip(p=0.5),
        A.VerticalFlip(p=0.5),
        A.Rotate(limit=30, p=0.5),
        A.GaussNoise(p=0.2),
        A.GaussBlur(p=0.2),
        A.RandomBrightnessContrast(p=0.3),
        A.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
        ToTensorV2(),
    ], keypoint_params=A.KeypointParams(format='xy'))


def get_val_transforms(size: int = 256) -> A.Compose:
    """
    验证/测试时的增强管道（仅标准化与 Resize）
    """
    return A.Compose([
        A.Resize(size, size),
        A.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
        ToTensorV2(),
    ])


def get_tta_transforms(size: int = 256, num_augments: int = 5):
    """
    Test Time Augmentation (TTA) - 返回多组增强变换
    """
    transforms_list = []
    for i in range(num_augments):
        if i == 0:
            # 原始
            transform = get_val_transforms(size)
        elif i == 1:
            # 水平翻转
            transform = A.Compose([
                A.Resize(size, size),
                A.HorizontalFlip(p=1.0),
                A.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
                ToTensorV2(),
            ])
        elif i == 2:
            # 垂直翻转
            transform = A.Compose([
                A.Resize(size, size),
                A.VerticalFlip(p=1.0),
                A.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
                ToTensorV2(),
            ])
        elif i == 3:
            # 旋转 90 度
            transform = A.Compose([
                A.Resize(size, size),
                A.Rotate(limit=90, p=1.0),
                A.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
                ToTensorV2(),
            ])
        else:
            # 轻微增强
            transform = A.Compose([
                A.Resize(size, size),
                A.RandomBrightnessContrast(p=0.5),
                A.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
                ToTensorV2(),
            ])
        transforms_list.append(transform)
    return transforms_list


if __name__ == "__main__":
    # 测试增强
    import cv2
    import matplotlib.pyplot as plt
    
    # 加载示例图片
    img = cv2.imread("data/train/images/sample.png")
    mask = cv2.imread("data/train/masks/sample.png", cv2.IMREAD_GRAYSCALE)
    
    if img is not None:
        train_transform = get_train_transforms()
        
        fig, axs = plt.subplots(2, 3, figsize=(12, 8))
        for i in range(6):
            augmented = train_transform(image=img, mask=mask)
            aug_img = augmented['image'].permute(1, 2, 0).numpy()
            aug_mask = augmented['mask']
            
            axs[i // 3, i % 3].imshow(aug_img)
            axs[i // 3, i % 3].set_title(f"Aug {i+1}")
            axs[i // 3, i % 3].axis('off')
        
        plt.tight_layout()
        plt.savefig("augmentation_demo.png", dpi=100, bbox_inches='tight')
        print("Saved augmentation demo to augmentation_demo.png")
