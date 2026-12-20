import unittest

from nim import Nim, NimAI


class TestNimAI(unittest.TestCase):
    def test_get_q_value_default(self):
        ai = NimAI()
        self.assertEqual(ai.get_q_value([1, 3, 5, 7], (2, 3)), 0)

    def test_get_q_value_stored(self):
        ai = NimAI()
        ai.q[((1, 3, 5, 7), (2, 3))] = -1
        self.assertEqual(ai.get_q_value([1, 3, 5, 7], (2, 3)), -1)

    def test_update_q_value(self):
        ai = NimAI(alpha=0.5)
        ai.update_q_value([1, 1], (0, 1), 0, 1, 0)
        self.assertAlmostEqual(ai.get_q_value([1, 1], (0, 1)), 0.5)

    def test_best_future_reward(self):
        ai = NimAI()
        ai.q[((1, 0), (0, 1))] = 1
        self.assertEqual(ai.best_future_reward([1, 0]), 1)
        self.assertEqual(ai.best_future_reward([0, 0]), 0)

    def test_choose_action_greedy(self):
        ai = NimAI(epsilon=1.0)
        ai.q[((2, 2), (0, 2))] = 1
        self.assertEqual(ai.choose_action([2, 2], epsilon=False), (0, 2))

    def test_choose_action_returns_valid(self):
        ai = NimAI(epsilon=1.0)
        action = ai.choose_action([2, 2], epsilon=True)
        self.assertIn(action, Nim.available_actions([2, 2]))


if __name__ == "__main__":
    unittest.main()