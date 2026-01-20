"""
Vesuvius Surface Detection - 损失函数集合
用于分割任务的多种损失函数实现
"""
import torch
import torch.nn as nn
import torch.nn.functional as F


class DiceLoss(nn.Module):
    """
    Dice Loss: 2 * |X ∩ Y| / (|X| + |Y|)
    直接优化 Dice 系数
    """
    def __init__(self, eps: float = 1e-7):
        super().__init__()
        self.eps = eps
    
    def forward(self, pred: torch.Tensor, gt: torch.Tensor) -> torch.Tensor:
        """
        Args:
            pred: (B, 1, H, W) logits
            gt: (B, 1, H, W) binary labels
        """
        pred = torch.sigmoid(pred)
        inter = (pred * gt).sum(dim=(2, 3))
        denom = pred.sum(dim=(2, 3)) + gt.sum(dim=(2, 3))
        dice = (2 * inter) / (denom + self.eps)
        return 1 - dice.mean()


class IoULoss(nn.Module):
    """
    IoU Loss: 1 - |X ∩ Y| / |X ∪ Y|
    直接优化 IoU 系数
    """
    def __init__(self, eps: float = 1e-7):
        super().__init__()
        self.eps = eps
    
    def forward(self, pred: torch.Tensor, gt: torch.Tensor) -> torch.Tensor:
        pred = torch.sigmoid(pred)
        inter = (pred * gt).sum(dim=(2, 3))
        union = (pred + gt - pred * gt).sum(dim=(2, 3))
        iou = inter / (union + self.eps)
        return 1 - iou.mean()


class FocalLoss(nn.Module):
    """
    Focal Loss: 用于处理类别不平衡
    FL(pt) = -alpha * (1 - pt)^gamma * log(pt)
    """
    def __init__(self, alpha: float = 0.25, gamma: float = 2.0):
        super().__init__()
        self.alpha = alpha
        self.gamma = gamma
    
    def forward(self, pred: torch.Tensor, gt: torch.Tensor) -> torch.Tensor:
        bce_loss = F.binary_cross_entropy_with_logits(pred, gt, reduction='none')
        pt = torch.exp(-bce_loss)
        focal_loss = self.alpha * (1 - pt) ** self.gamma * bce_loss
        return focal_loss.mean()


class CombinedLoss(nn.Module):
    """
    组合损失函数 = w1 * BCELoss + w2 * DiceLoss
    平衡像素级别和区域级别的损失
    """
    def __init__(self, w_bce: float = 0.5, w_dice: float = 0.5, eps: float = 1e-7):
        super().__init__()
        self.w_bce = w_bce
        self.w_dice = w_dice
        self.bce_loss = nn.BCEWithLogitsLoss()
        self.dice_loss = DiceLoss(eps=eps)
    
    def forward(self, pred: torch.Tensor, gt: torch.Tensor) -> torch.Tensor:
        bce = self.bce_loss(pred, gt)
        dice = self.dice_loss(pred, gt)
        return self.w_bce * bce + self.w_dice * dice


if __name__ == "__main__":
    # 简单测试
    pred = torch.randn(4, 1, 128, 128)  # 批量大小 4
    gt = torch.randint(0, 2, (4, 1, 128, 128)).float()
    
    losses = {
        "Dice": DiceLoss(),
        "IoU": IoULoss(),
        "Focal": FocalLoss(),
        "Combined": CombinedLoss(),
    }
    
    for name, loss_fn in losses.items():
        loss_val = loss_fn(pred, gt)
        print(f"{name:12} Loss: {loss_val.item():.4f}")
