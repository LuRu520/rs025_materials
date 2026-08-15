param([string]$Input = "examples/trajectories.example.jsonl", [string]$Output = "examples/metrics.example.json")
python evaluate.py --input $Input --output $Output
