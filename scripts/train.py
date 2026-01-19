import argparse
from pathlib import Path

import torch
import torch.nn as nn
from torch.utils.data import DataLoader

from src.dataset import SimpleSegDataset
from src.model_deeplab import build_model


def train(args):
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

    ds = SimpleSegDataset(root=args.data_dir, split="train", size=(args.size, args.size))
    dl = DataLoader(ds, batch_size=args.batch_size, shuffle=True, num_workers=2)

    model = build_model(num_classes=1, pretrained=True).to(device)
    optimizer = torch.optim.AdamW(model.parameters(), lr=args.lr)
    scaler = torch.cuda.amp.GradScaler(enabled=args.amp and device.type == "cuda")
    criterion = nn.BCEWithLogitsLoss()

    model.train()
    for epoch in range(args.epochs):
        total_loss = 0.0
        for batch in dl:
            imgs = batch["image"].to(device)
            masks = batch["mask"].to(device)

            optimizer.zero_grad(set_to_none=True)
            with torch.cuda.amp.autocast(enabled=args.amp and device.type == "cuda"):
                logits = model(imgs)["out"]
                logits = logits.squeeze(1)
                loss = criterion(logits, masks.squeeze(1))
            scaler.scale(loss).backward()
            scaler.step(optimizer)
            scaler.update()

            total_loss += loss.item() * imgs.size(0)
        avg = total_loss / len(ds)
        print(f"Epoch {epoch+1}/{args.epochs} - loss: {avg:.4f}")

    ckpt_dir = Path(args.checkpoints)
    ckpt_dir.mkdir(parents=True, exist_ok=True)
    path = ckpt_dir / "model.pt"
    torch.save(model.state_dict(), path)
    print(f"Saved checkpoint to {path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--data_dir", type=str, default="data")
    parser.add_argument("--batch_size", type=int, default=4)
    parser.add_argument("--epochs", type=int, default=1)
    parser.add_argument("--lr", type=float, default=1e-3)
    parser.add_argument("--size", type=int, default=256)
    parser.add_argument("--amp", action="store_true")
    parser.add_argument("--checkpoints", type=str, default="checkpoints")
    args = parser.parse_args()
    train(args)
