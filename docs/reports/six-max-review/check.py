"""Small analytic fixtures for the reporting math. Run with PYTHONPATH=."""
import unittest

import numpy as np

from continuations import compare
from hands import combine as hand_results
from reach import combine
from score import policy
from transfer import contrast


class Checks(unittest.TestCase):
    def test_nonpositive_ties_and_proportions(self):
        actual = policy(np.array([[0., -1, 0, -2], [1., -2, 3, 0]]))
        np.testing.assert_allclose(actual, [[1, 0, 0, 0], [.25, 0, .75, 0]])

    def test_constant_continuations(self):
        row = dict(regrets=[[1, 0, -1, 0, 0, 0]] * 32, legal=5)
        result = compare([row, row])
        self.assertEqual([result[k] for k in ("gain_bb", "tv1", "tv8", "se_bb")], [0.] * 4)

    def test_held_out_draws(self):
        # Both halves start with a misleading call. Averaging eight makes
        # fold the only positive label. The held-out margin is 28/16 BB.
        row = dict(regrets=[[-1, 0, 1, 0, 0, 0]]*2 + [[1, 0, -1, 0, 0, 0]]*30, legal=5)
        result = compare([row, row])
        self.assertEqual(result["gain_bb"], 1.75)
        self.assertEqual((result["tv1"], result["tv8"]), (1., 0.))

    def test_bank_rule_requires_consistency(self):
        def bank(delta):
            return {"contrasts": {k: {"all_rows": [delta, 0.1]}
                                  for k in ("wide6", "fixed", "band")}}
        passed = combine([bank(.2)]*3)["fixed"]
        self.assertAlmostEqual(passed["conditional_se"], .1/np.sqrt(3))
        self.assertTrue(passed["advance"])
        self.assertFalse(combine([bank(1.), bank(1.), bank(-.01)])["fixed"]["advance"])
        self.assertFalse(combine([bank(.01)]*3)["fixed"]["advance"])

    def test_complete_hands_keep_the_sign_rule_per_field(self):
        def bank(delta):
            return {field: {arm: {"absolute": [1., 2.], "delta": [value, .1]}
                            for arm in ("original", "fixed", "band", "wide6")}
                    for field, value in (("late", .5), ("net1", delta))}
        out = hand_results([bank(.5), bank(.5), bank(-.1)])
        self.assertTrue(out["late"]["fixed"]["passes"])
        self.assertFalse(out["net1"]["fixed"]["passes"])
        self.assertAlmostEqual(out["net1"]["fixed"]["delta"][0], .3)

    def test_shared_deals(self):
        # Replicating sibling rows or fitting the same policy three times
        # cannot manufacture more independent test deals.
        values = np.array([[1., 3.]*1024])
        first = contrast(values, values*0, np.arange(2048))
        more = np.tile(np.repeat(values, 3, axis=1), (3, 1))
        second = contrast(more, more*0, np.repeat(np.arange(2048), 3))
        self.assertAlmostEqual(first["conditional_se"], 1/np.sqrt(2047))
        self.assertAlmostEqual(second["conditional_se"], first["conditional_se"])
        self.assertTrue(second["screen"])
        self.assertFalse(contrast([values[0], -values[0]], values*0, np.arange(2048))["screen"])


if __name__ == "__main__":
    unittest.main()
