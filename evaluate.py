import argparse
import json
from pathlib import Path

from src.repro_metrics import summarize
from src.trajectory_schema import validate_trajectory_record


def load_records(path):
    records = []
    with Path(path).open(encoding="utf-8") as handle:
        for line_no, line in enumerate(handle, 1):
            if not line.strip():
                continue
            record = json.loads(line)
            if record.get("record_type", "task") != "task":
                continue
            errors = validate_trajectory_record(record)
            if errors:
                raise ValueError(f"{path}:{line_no}: " + "; ".join(errors))
            records.append(record)
    return records


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output")
    args = parser.parse_args()
    result = summarize(load_records(args.input))
    text = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    print(text, end="")
    if args.output:
        Path(args.output).write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
