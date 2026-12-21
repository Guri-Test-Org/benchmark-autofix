import unittest
from job_leases_batch import tenant_batch


class BatchTest(unittest.TestCase):
    def test_first_occurrence(self):
        rows = [{"tenant": "alpha", "event_id": 1}, {"tenant": "alpha", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "alpha"), rows[:1])

    def test_deduplicates_within_requested_tenant_in_input_order(self):
        rows = [
            {"tenant": "beta", "event_id": 1},
            {"tenant": "alpha", "event_id": 1, "payload": "first"},
            {"tenant": "alpha", "event_id": 2},
            {"tenant": "alpha", "event_id": 1, "payload": "later"},
        ]
        self.assertEqual(tenant_batch(rows, "alpha"), rows[1:3])

    def test_no_matching_tenant_returns_empty_batch(self):
        rows = [{"tenant": "beta", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "alpha"), [])
