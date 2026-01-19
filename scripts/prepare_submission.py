import argparse
from pathlib import Path
import zipfile


def main(args):
    preds_dir = Path(args.predictions)
    sub_path = Path(args.output)
    sub_path.parent.mkdir(parents=True, exist_ok=True)

    with zipfile.ZipFile(sub_path, 'w', zipfile.ZIP_DEFLATED) as zf:
        for p in preds_dir.glob("*.png"):
            zf.write(p, arcname=p.name)
    print(f"Wrote submission archive: {sub_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--predictions", type=str, default="outputs")
    parser.add_argument("--output", type=str, default="outputs/submission.zip")
    args = parser.parse_args()
    main(args)
