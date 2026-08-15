from collections import Counter
from statistics import mean


def _mean(values):
    return mean(values) if values else 0.0


def success_rate(records):
    return _mean([bool(r.get("success", False)) for r in records])


def step_efficiency(records):
    return _mean([r["expert_steps"] / r["actual_steps"] for r in records if r.get("actual_steps")])


def intervention_rate(records):
    return _mean([r["intervention_count"] / r["actual_steps"] for r in records if r.get("actual_steps")])


def error_recovery_rate(records):
    affected = [r for r in records if r.get("intervention_count", 0) > 0]
    return _mean([bool(r.get("recovered_after_intervention", False)) for r in affected])


def attribution_accuracy(records):
    labeled = [r for r in records if r.get("error_type") and r.get("predicted_error_type")]
    return _mean([r["error_type"] == r["predicted_error_type"] for r in labeled])


def fleiss_kappa(labels_by_item):
    if not labels_by_item:
        return 0.0
    n = len(labels_by_item[0])
    if n < 2 or any(len(labels) != n for labels in labels_by_item):
        raise ValueError("all items need the same number of raters")
    categories = sorted({label for labels in labels_by_item for label in labels})
    p_i = []
    for labels in labels_by_item:
        counts = Counter(labels)
        p_i.append(sum(v * (v - 1) for v in counts.values()) / (n * (n - 1)))
    p_bar = _mean(p_i)
    p_j = {c: _mean([labels.count(c) / n for labels in labels_by_item]) for c in categories}
    p_e = sum(v * v for v in p_j.values())
    return (p_bar - p_e) / (1 - p_e) if p_e < 1 else 1.0


def summarize(records):
    return {"n": len(records), "SR": success_rate(records), "SE": step_efficiency(records), "IR": intervention_rate(records), "ERR": error_recovery_rate(records), "L_res": _mean([r.get("residual_mean", 0.0) for r in records]), "attribution_accuracy": attribution_accuracy(records)}
