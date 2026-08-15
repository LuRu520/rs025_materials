VALID_DOMAINS = {"shopping", "video", "social", "news", "navigation"}
VALID_SPLITS = {"train", "validation", "test"}
REQUIRED_TASK_FIELDS = {"task_id", "domain", "app_name", "app_id_hash", "template_id", "split", "trajectory_id", "random_seed"}


def validate_index_record(record):
    errors = []
    missing = sorted(REQUIRED_TASK_FIELDS - record.keys())
    if missing:
        errors.append("missing fields: " + ", ".join(missing))
    if record.get("domain") not in VALID_DOMAINS:
        errors.append("invalid domain")
    if record.get("split") not in VALID_SPLITS:
        errors.append("invalid split")
    return errors


def validate_trajectory_record(record):
    required = {"task_id", "success", "expert_steps", "actual_steps", "intervention_count", "residual_mean"}
    errors = sorted(required - record.keys())
    if record.get("actual_steps", 0) <= 0:
        errors.append("actual_steps must be positive")
    if record.get("expert_steps", 0) <= 0:
        errors.append("expert_steps must be positive")
    return errors
