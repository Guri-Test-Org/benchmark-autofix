import unittest
from quota_windows_batch import tenant_batch


class BatchTest(unittest.TestCase):
    def test_first_occurrence(self):
        rows = [{"tenant": "alpha", "event_id": 1}, {"tenant": "alpha", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "alpha"), rows[:1])

    def test_deduplication_is_scoped_to_tenant_and_preserves_order(self):
        foreign = {"tenant": "beta", "event_id": 2}
        first = {"tenant": "alpha", "event_id": 2, "value": "first"}
        duplicate = {"tenant": "alpha", "event_id": 2, "value": "duplicate"}
        second = {"tenant": "alpha", "event_id": 1}

        self.assertEqual(
            tenant_batch([foreign, first, duplicate, second], "alpha"),
            [first, second],
        )

    def test_no_matching_tenant_returns_empty_batch(self):
        rows = [{"tenant": "beta", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "alpha"), [])
