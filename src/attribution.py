ERROR_TYPES = {"environment_blockage", "visual_grounding_offset", "asynchronous_loading_or_false_jump", "semantic_target_misselection", "content_flow_shift"}


def validate_causal_attribution(c_t):
    errors = []
    if c_t.get("error_type") not in ERROR_TYPES:
        errors.append("unknown error_type")
    if not isinstance(c_t.get("confidence"), (int, float)) or not 0 <= c_t["confidence"] <= 1:
        errors.append("confidence must be in [0, 1]")
    for field in ("evidence_region", "affected_state_factors", "corrective_action_constraint"):
        if field not in c_t:
            errors.append("missing C_t field: " + field)
    intervention = c_t.get("I_new", {})
    for field in ("safe_node", "forbidden_actions", "recommended_actions", "attention_anchor", "replanning_constraint"):
        if field not in intervention:
            errors.append("missing I_new field: " + field)
    return errors
