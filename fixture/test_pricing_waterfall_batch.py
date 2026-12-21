import unittest
from pricing_waterfall_batch import tenant_batch


class BatchTest(unittest.TestCase):
    def test_first_occurrence(self):
        rows = [{"tenant": "alpha", "event_id": 1}, {"tenant": "alpha", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "alpha"), rows[:1])

    def test_foreign_event_id_does_not_hide_matching_record(self):
        rows = [
            {"tenant": "beta", "event_id": 1},
            {"tenant": "alpha", "event_id": 1, "amount": 10},
            {"tenant": "alpha", "event_id": 1, "amount": 20},
            {"tenant": "alpha", "event_id": 2},
        ]
        self.assertEqual(tenant_batch(rows, "alpha"), [rows[1], rows[3]])

    def test_no_matching_records_returns_empty_batch(self):
        rows = [{"tenant": "beta", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "alpha"), [])
