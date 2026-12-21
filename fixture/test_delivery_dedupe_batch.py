import unittest
from delivery_dedupe_batch import tenant_batch


class BatchTest(unittest.TestCase):
    def test_first_occurrence(self):
        rows = [{"tenant": "alpha", "event_id": 1}, {"tenant": "alpha", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "alpha"), rows[:1])

    def test_other_tenant_does_not_claim_event_id(self):
        beta = {"tenant": "beta", "event_id": 1}
        first = {"tenant": "alpha", "event_id": 1, "payload": "first"}
        duplicate = {"tenant": "alpha", "event_id": 1, "payload": "duplicate"}
        second = {"tenant": "alpha", "event_id": 2}
        self.assertEqual(tenant_batch([beta, first, duplicate, second], "alpha"), [first, second])

    def test_no_matching_tenant(self):
        self.assertEqual(tenant_batch([{"tenant": "beta", "event_id": 1}], "alpha"), [])
