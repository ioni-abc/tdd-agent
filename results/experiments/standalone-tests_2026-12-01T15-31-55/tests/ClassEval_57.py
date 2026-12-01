import unittest


import unittest

class AgentTest_mrr(unittest.TestCase):

    def test_mrr_1(self):
        # Single tuple: first correct answer at rank 1 gives reciprocal rank 1.0
        mean_rr, per_input = MetricsCalculator2.mrr(([1, 0, 1, 0], 4))
        self.assertAlmostEqual(mean_rr, 1.0)
        self.assertEqual(len(per_input), 1)
        self.assertAlmostEqual(per_input[0], 1.0)

    def test_mrr_2(self):
        # List of tuples from the docstring example
        mean_rr, per_input = MetricsCalculator2.mrr(
            [([1, 0, 1, 0], 4), ([0, 1, 0, 1], 4)]
        )
        self.assertAlmostEqual(mean_rr, 0.75)
        self.assertEqual(len(per_input), 2)
        self.assertAlmostEqual(per_input[0], 1.0)
        self.assertAlmostEqual(per_input[1], 0.5)

    def test_mrr_3(self):
        # Single tuple: first correct answer at rank 3 gives reciprocal rank 1/3
        mean_rr, per_input = MetricsCalculator2.mrr(([0, 0, 1, 0], 4))
        self.assertAlmostEqual(mean_rr, 1 / 3)
        self.assertEqual(len(per_input), 1)
        self.assertAlmostEqual(per_input[0], 1 / 3)

    def test_mrr_4(self):
        # Three inputs: reciprocal ranks 1.0, 1/3 and 0.5, mean is their average
        mean_rr, per_input = MetricsCalculator2.mrr(
            [([1, 0], 2), ([0, 0, 1], 3), ([0, 1], 2)]
        )
        self.assertEqual(len(per_input), 3)
        self.assertAlmostEqual(per_input[0], 1.0)
        self.assertAlmostEqual(per_input[1], 1 / 3)
        self.assertAlmostEqual(per_input[2], 0.5)
        self.assertAlmostEqual(mean_rr, (1.0 + 1 / 3 + 0.5) / 3)

    def test_mrr_5(self):
        # Single tuple with first correct answer at rank 2, different ground truth total
        mean_rr, per_input = MetricsCalculator2.mrr(([0, 1, 1, 0], 10))
        self.assertAlmostEqual(mean_rr, 0.5)
        self.assertEqual(len(per_input), 1)
        self.assertAlmostEqual(per_input[0], 0.5)

import unittest

class AgentTest_map(unittest.TestCase):

    def test_map_1(self):
        # Single tuple from the docstring: relevant at ranks 1 and 3 with 4 ground truth items.
        # Precision at those ranks is 1 and 2/3, so AP = (1 + 2/3) / 4 = 5/12.
        mean_ap, per_input = MetricsCalculator2.map(([1, 0, 1, 0], 4))
        self.assertAlmostEqual(mean_ap, 5 / 12)
        self.assertEqual(len(per_input), 1)
        self.assertAlmostEqual(per_input[0], 5 / 12)

    def test_map_2(self):
        # List of tuples from the docstring example.
        # First AP = 5/12; second has relevant at ranks 2 and 4, so AP = (1/2 + 2/4) / 4 = 0.25.
        mean_ap, per_input = MetricsCalculator2.map(
            [([1, 0, 1, 0], 4), ([0, 1, 0, 1], 4)]
        )
        self.assertAlmostEqual(mean_ap, 1 / 3)
        self.assertEqual(len(per_input), 2)
        self.assertAlmostEqual(per_input[0], 5 / 12)
        self.assertAlmostEqual(per_input[1], 0.25)

    def test_map_3(self):
        # Ground truth total is the denominator: same ranking as the first docstring
        # example but with 2 ground truth items, so AP = (1 + 2/3) / 2 = 5/6.
        mean_ap, per_input = MetricsCalculator2.map(([1, 0, 1, 0], 2))
        self.assertAlmostEqual(mean_ap, 5 / 6)
        self.assertEqual(len(per_input), 1)
        self.assertAlmostEqual(per_input[0], 5 / 6)

    def test_map_4(self):
        # No correct answers in the result list gives an average precision of 0.
        mean_ap, per_input = MetricsCalculator2.map(([0, 0, 0], 3))
        self.assertAlmostEqual(mean_ap, 0.0)
        self.assertEqual(len(per_input), 1)
        self.assertAlmostEqual(per_input[0], 0.0)

    def test_map_5(self):
        # Perfect ranking in both inputs: every relevant item precedes the wrong ones,
        # so each AP is 1.0 and the mean is 1.0.
        mean_ap, per_input = MetricsCalculator2.map(
            [([1, 1, 0], 2), ([1, 1, 0, 0], 2)]
        )
        self.assertAlmostEqual(mean_ap, 1.0)
        self.assertEqual(len(per_input), 2)
        self.assertAlmostEqual(per_input[0], 1.0)
        self.assertAlmostEqual(per_input[1], 1.0)