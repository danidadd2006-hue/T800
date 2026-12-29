from dataclasses import dataclass
from enum import Enum


class ActionRisk(str, Enum):
    LOW = "low"
    CONSEQUENTIAL = "consequential"


@dataclass(frozen=True)
class ActionProposal:
    action: str
    risk: ActionRisk
    description: str


@dataclass(frozen=True)
class PolicyDecision:
    permitted: bool
    requires_human_approval: bool
    reason: str


def evaluate_action(proposal: ActionProposal) -> PolicyDecision:
    """Fail-closed starter policy; this module does not execute actions."""
    if not proposal.action.strip() or not proposal.description.strip():
        return PolicyDecision(False, False, "Action and description are required.")
    if proposal.risk is ActionRisk.CONSEQUENTIAL:
        return PolicyDecision(
            False, True, "Consequential actions require explicit human approval."
        )
    return PolicyDecision(
        False, False, "No actions are executable in the initial offline prototype."
    )
