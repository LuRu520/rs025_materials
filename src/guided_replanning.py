from dataclasses import dataclass, field


@dataclass
class StateNode:
    node_id: str
    residual: float
    task_anchor_valid: bool
    parent_id: str | None = None
    action: str | None = None
    children: list[str] = field(default_factory=list)


@dataclass
class Constraints:
    forbidden_actions: set[str] = field(default_factory=set)
    recommended_actions: set[str] = field(default_factory=set)
    required_anchor: str | None = None
    safe_node: str | None = None


def locate_safe_node(history, threshold):
    for node in reversed(history):
        if node.residual <= threshold and node.task_anchor_valid:
            return node
    return None


def constraints_from_intervention(intervention):
    return Constraints(
        forbidden_actions=set(intervention.get("forbidden_actions", [])),
        recommended_actions=set(intervention.get("recommended_actions", [])),
        required_anchor=intervention.get("attention_anchor"),
        safe_node=intervention.get("safe_node"),
    )


def prune_actions(actions, constraints):
    kept = [a for a in actions if a.get("name") not in constraints.forbidden_actions]
    if constraints.recommended_actions:
        preferred = [a for a in kept if a.get("name") in constraints.recommended_actions]
        return preferred + [a for a in kept if a not in preferred] if preferred else kept
    return kept


def constrained_replan(history, actions, intervention, threshold):
    safe = locate_safe_node(history, threshold)
    constraints = constraints_from_intervention(intervention)
    constraints.safe_node = constraints.safe_node or (safe.node_id if safe else None)
    return constraints.safe_node, prune_actions(actions, constraints)
