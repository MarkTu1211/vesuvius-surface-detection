import argparse
from pathlib import Path

import torch
from PIL import Image
import torchvision.transforms as T

from src.model_deeplab import build_model


def infer(args):
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model = build_model(num_classes=1, pretrained=False).to(device)

    ckpt = torch.load(args.checkpoint, map_location=device)
    model.load_state_dict(ckpt)
    model.eval()

    tf = T.Compose([
        T.Resize((args.size, args.size)),
        T.ToTensor(),
    ])

    inp_dir = Path(args.images)
    out_dir = Path(args.outputs)
    out_dir.mkdir(parents=True, exist_ok=True)

    with torch.no_grad():
        for img_path in inp_dir.glob("*.png"):
            img = Image.open(img_path).convert("RGB")
            x = tf(img).unsqueeze(0).to(device)
            logits = model(x)["out"].sigmoid().cpu().squeeze(0).squeeze(0).numpy()
            mask = Image.fromarray((logits * 255).astype("uint8"))
            mask = mask.resize(img.size)
            mask.save(out_dir / f"{img_path.stem}_pred.png")
            print(f"Saved {img_path.stem}_pred.png")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--images", type=str, default="data/test/images")
    parser.add_argument("--checkpoint", type=str, default="checkpoints/model.pt")
    parser.add_argument("--outputs", type=str, default="outputs")
    parser.add_argument("--size", type=int, default=256)
    args = parser.parse_args()
    infer(args)
