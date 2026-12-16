"""Algoritmalar için otomatik doğrulama testleri."""

import random
import unittest

from algorithms import (
    brute_force,
    greedy,
    backtracking,
    dp_memoization,
    dp_tabulation,
)


class KnapsackTests(unittest.TestCase):
    def test_known_example(self):
        weights = [2, 3, 4, 5]
        values = [3, 4, 5, 8]
        capacity = 8
        expected = 12
        self.assertEqual(brute_force(weights, values, capacity)[0], expected)
        self.assertEqual(backtracking(weights, values, capacity)[0], expected)
        self.assertEqual(dp_memoization(weights, values, capacity)[0], expected)
        self.assertEqual(dp_tabulation(weights, values, capacity)[0], expected)

    def test_one_hundred_random_instances(self):
        rng = random.Random(2026)
        for case_no in range(100):
            n = rng.randint(1, 20)
            weights = [rng.randint(1, 100) for _ in range(n)]
            values = [rng.randint(1, 1000) for _ in range(n)]
            capacity = rng.randint(1, 250)

            reference = brute_force(weights, values, capacity)[0]
            self.assertEqual(
                backtracking(weights, values, capacity)[0],
                reference,
                msg=f"Backtracking uyuşmazlığı: test {case_no + 1}",
            )
            self.assertEqual(
                dp_memoization(weights, values, capacity)[0],
                reference,
                msg=f"Memoization uyuşmazlığı: test {case_no + 1}",
            )
            self.assertEqual(
                dp_tabulation(weights, values, capacity)[0],
                reference,
                msg=f"Tabulation uyuşmazlığı: test {case_no + 1}",
            )

            greedy_value, greedy_items = greedy(weights, values, capacity)
            self.assertLessEqual(
                sum(weights[i] for i in greedy_items), capacity
            )
            self.assertEqual(
                greedy_value, sum(values[i] for i in greedy_items)
            )


    def test_memoization_handles_one_thousand_items(self):
        weights = [1] * 1000
        values = [1] * 1000
        result, selected = dp_memoization(weights, values, 10)
        self.assertEqual(result, 10)
        self.assertEqual(len(selected), 10)

    def test_greedy_counterexample(self):
        # Greedy önce oranı 6 olan 1. nesneyi seçer.
        # Bu seçimden sonra kalan kapasite, 3. nesneyi almaya yetmez.
        # Optimal çözüm ise 2. ve 3. nesneleri birlikte seçer.
        weights = [10, 20, 30]
        values = [60, 100, 120]
        capacity = 50
        self.assertEqual(greedy(weights, values, capacity)[0], 160)
        self.assertEqual(dp_tabulation(weights, values, capacity)[0], 220)


if __name__ == "__main__":
    unittest.main(verbosity=2)
