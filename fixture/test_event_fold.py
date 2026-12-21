import unittest
from event_fold import project


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            project([('a',2,8),('a',1,4),('b',1,0)]),
            {'a': 8, 'b': 0},
        )

    def test_boundary(self):
        self.assertEqual(
            project([('a',1,0),('a',1,0),('a',2,None)]),
            {},
        )

    def test_regression(self):
        self.assertEqual(
            project([('a',2,None),('a',1,1)]),
            {},
        )

    def test_interaction(self):
        with self.assertRaises(ValueError):
            project([('a',2,5),('a',2,7)])

    def test_unseen(self):
        with self.assertRaises(ValueError):
            project([('a',2,5),('a',3,7),('a',2,6)])

    def test_conflict_after_first_seen_stale_version(self):
        with self.assertRaises(ValueError):
            project([('a',3,7),('a',2,5),('a',2,6)])

    def test_restore_after_tombstone_preserves_projection_order(self):
        result = project([('a',1,1),('b',1,2),('a',2,None),
                          ('a',1,1),('a',3,3)])
        self.assertEqual(list(result.items()), [('b', 2), ('a', 3)])

    def test_comparable_unhashable_versions(self):
        self.assertEqual(project([('a',[2],5),('a',[1],4),('a',[2],5)]),
                         {'a': 5})
        with self.assertRaises(ValueError):
            project([('a',[2],5),('a',[2],6)])

    def test_event_formats(self):
        from event_fold_formats import accepts
        for fmt in ("json", "csv", " NDJSON "):
            self.assertTrue(accepts(fmt))
        self.assertFalse(accepts("js"))
