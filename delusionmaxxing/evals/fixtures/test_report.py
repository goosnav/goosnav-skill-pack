"""Existing contract tests for the synthetic optimization exercise."""
import unittest

from report import report


class ReportTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(report([]), [])

    def test_counts_bytes_and_rank(self):
        self.assertEqual(report([("b", 3), ("a", 4), ("b", 2)]), [
            {"user": "b", "events": 2, "bytes": 5},
            {"user": "a", "events": 1, "bytes": 4},
        ])

    def test_ties_use_name_and_top_limits(self):
        self.assertEqual(report([("z", 0), ("a", 0)], top=1), [
            {"user": "a", "events": 1, "bytes": 0},
        ])

    def test_one_pass_generator(self):
        self.assertEqual(report((("a", n) for n in range(3))), [
            {"user": "a", "events": 3, "bytes": 3},
        ])

    def test_input_unchanged(self):
        records = [["z", 2], ["a", 4], ["z", 1]]
        snapshot = [record[:] for record in records]
        report(records)
        self.assertEqual(records, snapshot)

    def test_invalid_records_even_when_top_zero(self):
        for invalid in (("a", -1), ("a", 1.5), (1, 3), ("a", "3")):
            with self.subTest(invalid=invalid):
                with self.assertRaisesRegex(ValueError, "invalid event"):
                    report([("valid", 1), invalid], top=0)

    def test_zero_and_negative_top(self):
        self.assertEqual(report([("a", 1)], top=0), [])
        with self.assertRaisesRegex(ValueError, "top must be nonnegative"):
            report([], top=-1)

    def test_empty_user_large_integer_and_bool(self):
        self.assertEqual(report([("", 10**30), ("", True)]), [
            {"user": "", "events": 2, "bytes": 10**30 + 1},
        ])

    def test_bad_record_shape(self):
        with self.assertRaises(ValueError):
            report([("a", 1, 2)])


if __name__ == "__main__":
    unittest.main()
