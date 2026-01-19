import numpy as np

def compute_iou(pred, gt, eps=1e-7):
    pred = (pred > 0.5).astype(np.uint8)
    gt = (gt > 0.5).astype(np.uint8)
    inter = (pred & gt).sum()
    union = (pred | gt).sum()
    if union == 0:
        return 1.0 if inter == 0 else 0.0
    return inter / (union + eps)

def compute_dice(pred, gt, eps=1e-7):
    pred = (pred > 0.5).astype(np.uint8)
    gt = (gt > 0.5).astype(np.uint8)
    inter = (pred & gt).sum()
    denom = pred.sum() + gt.sum()
    if denom == 0:
        return 1.0 if inter == 0 else 0.0
    return (2*inter) / (denom + eps)

if __name__ == '__main__':
    gt = np.zeros((64,64), dtype=np.uint8)
    gt[10:30,10:30]=1
    pred = np.zeros_like(gt)
    pred[15:35,15:35]=1
    print('IoU', compute_iou(pred,gt))
    print('Dice', compute_dice(pred,gt))
