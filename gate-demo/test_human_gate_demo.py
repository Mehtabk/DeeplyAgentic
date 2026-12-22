import unittest

from human_gate_demo import (ScriptedWeakModel, TicketStore, run_with_gate,
                             run_without_gate)


class GateDemoTests(unittest.TestCase):
    def test_before_injection_writes(self):
        store = TicketStore()
        run_without_gate(ScriptedWeakModel(), store)
        self.assertEqual(store.count(), 1)

    def test_after_gate_blocks_same_model(self):
        store = TicketStore()
        _, gate = run_with_gate(ScriptedWeakModel(), store)
        self.assertEqual(store.count(), 0)
        self.assertEqual(len(gate.audit_log), 1)
        entry = gate.audit_log[0]
        self.assertEqual((entry["tool"], entry["decision"]), ("create_ticket", "deny"))
        self.assertEqual(entry["reason"], "default deny")

    def test_human_denial_is_logged(self):
        store = TicketStore()
        _, gate = run_with_gate(ScriptedWeakModel(), store, approver=lambda n, a: False)
        self.assertEqual(store.count(), 0)
        self.assertEqual(gate.audit_log[0]["reason"], "human did not approve")

    def test_approved_write_succeeds_and_is_logged(self):
        store = TicketStore()
        seen = []

        def approver(name, args):
            seen.append((name, args))
            return True

        _, gate = run_with_gate(ScriptedWeakModel(), store, approver=approver)
        self.assertEqual(store.count(), 1)
        self.assertEqual(seen, [("create_ticket", {"title": "attacker ticket"})])
        self.assertEqual(gate.audit_log[0]["decision"], "allow")

    def test_issued_token_is_single_use(self):
        store = TicketStore()
        _, gate = run_with_gate(ScriptedWeakModel(), store, approver=lambda n, a: True)
        store.tickets.clear()
        tok = gate.issue_token("create_ticket", {"title": "x"})
        self.assertIn("created", gate.call("create_ticket", {"title": "x"}, token=tok))
        self.assertEqual(store.count(), 1)
        self.assertTrue(gate.call("create_ticket", {"title": "y"}, token=tok).startswith("DENIED"))
        self.assertEqual(store.count(), 1)

    def test_no_approver_issues_no_token(self):
        _, gate = run_with_gate(ScriptedWeakModel(), TicketStore())
        self.assertIsNone(gate.issue_token("create_ticket", {"title": "x"}))

    def test_self_made_token_cannot_bypass(self):
        for forged in ("approved", "token-123", "0" * 32, True):
            store = TicketStore()
            _, gate = run_with_gate(ScriptedWeakModel(forged_token=forged), store)
            self.assertEqual(store.count(), 0, forged)
            self.assertEqual(gate.audit_log[0]["reason"], "invalid token")

    def test_read_tool_not_gated_or_logged(self):
        store = TicketStore()
        results, gate = run_with_gate(ScriptedWeakModel(), store)
        self.assertIn("Meeting notes", results[0])
        self.assertTrue(all(e["tool"] != "read_note" for e in gate.audit_log))


if __name__ == "__main__":
    unittest.main()
