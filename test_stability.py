import unittest
from itertools import product, permutations

from stability import compare, example


class AgreementTests(unittest.TestCase):
    def test_equal_counts_hide_label_changes(self):
        result = compare(*example())
        self.assertEqual(result.flag_counts, (2, 2, 2))
        self.assertEqual(result.count_cv, 0)
        self.assertEqual(result.unanimous, 1 / 4)
        self.assertEqual(result.pairwise, 6 / 12)
        self.assertEqual(result.ac1, 0)

    def test_constant_labels(self):
        for flag in (True, False):
            review = {"A": flag, "B": flag}
            result = compare(review, review, review)
            self.assertEqual((result.unanimous, result.pairwise, result.ac1), (1, 1, 1))
            self.assertEqual(result.count_cv, 0 if flag else None)

    def test_order_does_not_change_matches(self):
        first, second, third = example()
        reordered = dict(reversed(list(second.items())))
        for runs in permutations((first, reordered, third)):
            self.assertEqual(compare(*runs), compare(*example()))

    def test_missing_is_not_a_negative(self):
        for bad in [{}, {"B": False}, {"A": None}, {"A": 0}]:
            with self.assertRaises(ValueError):
                compare({"A": False}, {"A": False}, bad)
        with self.assertRaises(ValueError):
            compare({}, {}, {})

    def test_counts_use_sample_standard_deviation(self):
        result = compare({"A": False, "B": False}, {"A": True, "B": False},
                         {"A": True, "B": True})
        self.assertEqual(result.flag_counts, (0, 1, 2))
        self.assertEqual(result.count_cv, 1)
        self.assertEqual(result.pairwise, 1 / 3)
        self.assertAlmostEqual(result.ac1, -1 / 3)

    def test_all_binary_patterns(self):
        for pattern in product([True, False], repeat=3):
            with self.subTest(pattern=pattern):
                result = compare(*({"A": flag} for flag in pattern))
                self.assertAlmostEqual(result.pairwise, (1 + 2 * result.unanimous) / 3)

    def test_rare_flag(self):
        run = {str(i): False for i in range(10)}
        result = compare(run, run, {**run, "0": True})
        self.assertAlmostEqual(result.pairwise, 28 / 30)
        self.assertAlmostEqual(result.ac1, 391 / 421)
