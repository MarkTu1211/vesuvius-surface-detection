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
    return (2 * inter) / (denom + eps)

if __name__ == "__main__":
    # Example 1: small test (from local version)
    gt1 = np.zeros((64, 64), dtype=np.uint8)
    gt1[10:30, 10:30] = 1
    pred1 = np.zeros_like(gt1)
    pred1[15:35, 15:35] = 1
    print("Example 1 - IoU:", compute_iou(pred1, gt1))
    print("Example 1 - Dice:", compute_dice(pred1, gt1))

    # Example 2: larger test (from remote version)
    gt2 = np.zeros((128, 128), dtype=np.uint8)
    gt2[30:80, 30:80] = 1
    pred2 = np.zeros_like(gt2)
    pred2[40:90, 40:90] = 1
    print("Example 2 - IoU:", compute_iou(pred2, gt2))
    print("Example 2 - Dice:", compute_dice(pred2, gt2))