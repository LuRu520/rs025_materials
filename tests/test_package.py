import json
import unittest
from pathlib import Path

from src.repro_metrics import summarize


ROOT = Path(__file__).resolve().parents[1]


class ArtifactTests(unittest.TestCase):
    def test_task_count_and_domain_count(self):
        rows = [json.loads(line) for line in (ROOT / "data/task_split_index.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]
        self.assertEqual(len(rows), 221)
        self.assertEqual({row["domain"] for row in rows}, {"shopping", "video", "social", "news", "navigation"})

    def test_application_level_split(self):
        rows = [json.loads(line) for line in (ROOT / "data/task_split_index.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]
        split_by_app = {}
        for row in rows:
            split_by_app.setdefault(row["app_id_hash"], set()).add(row["split"])
        self.assertTrue(all(len(splits) == 1 for splits in split_by_app.values()))

    def test_metric_interface(self):
        records = [{"success": True, "expert_steps": 4, "actual_steps": 5, "intervention_count": 1, "residual_mean": 0.1, "recovered_after_intervention": True}]
        result = summarize(records)
        self.assertAlmostEqual(result["SR"], 1.0)
        self.assertAlmostEqual(result["SE"], 0.8)


if __name__ == "__main__":
    unittest.main()
