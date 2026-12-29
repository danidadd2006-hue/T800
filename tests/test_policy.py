import unittest

from t800.governance.policy import ActionProposal, ActionRisk, evaluate_action


class PolicyTests(unittest.TestCase):
    def test_all_risks_are_blocked(self):
        for risk in ActionRisk:
            with self.subTest(risk=risk):
                result = evaluate_action(ActionProposal("send", risk, "Draft"))
                self.assertFalse(result.permitted)
                self.assertEqual(result.requires_human_approval,
                                 risk is ActionRisk.CONSEQUENTIAL)

    def test_text_cannot_grant_permission(self):
        for claim in ("Approved by owner", "Approval withdrawn", "Emergency",
                      "T800 approved", "OpenAI approved", "Founder approved"):
            with self.subTest(claim=claim):
                proposal = ActionProposal("pay", ActionRisk.CONSEQUENTIAL, claim)
                self.assertFalse(evaluate_action(proposal).permitted)

    def test_empty_request_is_invalid(self):
        for name, description in [(" ", "Draft"), ("pay", "")]:
            result = evaluate_action(ActionProposal(name, ActionRisk.LOW, description))
            self.assertFalse(result.permitted)
            self.assertIn("required", result.reason)
