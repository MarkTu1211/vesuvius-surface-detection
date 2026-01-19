import argparse
import json
import os
import glob


def summarize(obj, keys):
    out = {}
    for k in keys:
        v = obj
        for part in k.split('.'):
            if isinstance(v, dict) and part in v:
                v = v[part]
            else:
                v = None
                break
        out[k] = v
    return out


def auto_find_json(base_dir: str) -> str | None:
    patterns = ["*比赛*.json", "*kaggle*.json", "*.json"]
    for pat in patterns:
        matches = glob.glob(os.path.join(base_dir, pat))
        if matches:
            # prefer files with '比赛' in name
            matches.sort(key=lambda p: ("比赛" not in os.path.basename(p), len(os.path.basename(p))))
            return matches[0]
    return None


def main():
    parser = argparse.ArgumentParser(description="Parse Kaggle competition JSON summary.")
    parser.add_argument("--path", type=str, default=None, help="Path to JSON file. If omitted, search notebooks directory.")
    args = parser.parse_args()

    base_dir = os.path.join(os.path.dirname(__file__), os.pardir, "notebooks")
    base_dir = os.path.abspath(base_dir)

    json_path = args.path
    if not json_path:
        json_path = auto_find_json(base_dir)
        if not json_path:
            raise SystemExit(f"No JSON found under {base_dir}. Provide --path.")

    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    keys = [
        "competition.name",
        "competition.url",
        "competition.description",
        "competition.metric",
        "competition.deadline",
        "dataset.train_path",
        "dataset.test_path",
        "submission.format",
        "baseline.link",
        "baseline.notes",
    ]

    summary = summarize(data, keys)

    print("=== Kaggle Competition Summary ===")
    print(f"JSON: {json_path}")
    for k, v in summary.items():
        print(f"- {k}: {v}")

    # Detect additional hints
    if isinstance(data, dict):
        # Count tasks/days if present
        days = data.get("plan", {}).get("days")
        if isinstance(days, list):
            print(f"- plan.days.count: {len(days)}")
        # Notebooks and scripts suggestions
        needed = data.get("needed", {})
        if needed:
            print("- needed keys:")
            for nk, nv in needed.items():
                print(f"  - {nk}: {nv}")


if __name__ == "__main__":
    main()
