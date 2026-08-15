import argparse
import hashlib
import json
from pathlib import Path


def stable_hash(value):
    return hashlib.sha256(value.encode()).hexdigest()[:16]


def assign_split(app_id, seed):
    value = int(hashlib.sha256(f"{seed}:{app_id}".encode()).hexdigest()[:8], 16) / 0xFFFFFFFF
    return "train" if value < 0.70 else ("validation" if value < 0.85 else "test")


def build(input_path, output_path, seed):
    app_splits, rows = {}, []
    for line_no, line in enumerate(Path(input_path).read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        item = json.loads(line)
        for field in ("task_id", "domain", "app_id", "template_id", "trajectory_id"):
            if field not in item:
                raise ValueError(f"line {line_no}: missing {field}")
        app_id = str(item["app_id"])
        app_splits.setdefault(app_id, assign_split(app_id, seed))
        rows.append({"record_type": "task", "task_id": item["task_id"], "domain": item["domain"], "app_name": item.get("app_name", "anonymous_app"), "app_id_hash": stable_hash(app_id), "template_id": item["template_id"], "split": app_splits[app_id], "trajectory_id": item["trajectory_id"], "random_seed": seed, "perturbation_type": item.get("perturbation_type")})
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    Path(output_path).write_text("\n".join(json.dumps(row, ensure_ascii=False) for row in rows) + "\n", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Build application-isolated task index")
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--seed", type=int, default=2025)
    args = parser.parse_args()
    build(args.input, args.output, args.seed)
