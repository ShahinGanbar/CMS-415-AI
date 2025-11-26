"""
Unit tests.
"""

import unittest
import sys
from .game import initial_state, result, winner, terminal, utility
from .agent import minimax, minimax_ab, evaluate

class TestGameEngine(unittest.TestCase):
    def test_initial_state(self):
        state = initial_state(3, 3)
        self.assertEqual(state['m'], 3)
        self.assertEqual(state['k'], 3)
        self.assertEqual(state['turn'], 'X')
        self.assertEqual(len(state['board']), 3)
        self.assertEqual(len(state['board'][0]), 3)

    def test_winner_row(self):
        state = initial_state(3, 3)
        state['board'][0] = ['X', 'X', 'X']
        self.assertEqual(winner(state), 'X')

    def test_winner_col(self):
        state = initial_state(3, 3)
        state['board'][0][0] = 'O'
        state['board'][1][0] = 'O'
        state['board'][2][0] = 'O'
        self.assertEqual(winner(state), 'O')

    def test_winner_diag(self):
        state = initial_state(3, 3)
        state['board'][0][0] = 'X'
        state['board'][1][1] = 'X'
        state['board'][2][2] = 'X'
        self.assertEqual(winner(state), 'X')

    def test_winner_anti_diag(self):
        state = initial_state(3, 3)
        state['board'][0][2] = 'O'
        state['board'][1][1] = 'O'
        state['board'][2][0] = 'O'
        self.assertEqual(winner(state), 'O')

    def test_terminal_full_board(self):
        state = initial_state(3, 3)
        state['board'] = [
            ['X', 'O', 'X'],
            ['X', 'O', 'O'],
            ['O', 'X', 'X']
        ]
        # No winner here
        self.assertIsNone(winner(state))
        self.assertTrue(terminal(state))
        self.assertEqual(utility(state), 0)

class TestAIAgent(unittest.TestCase):
    def test_minimax_optimality(self):
        # In 3x3, X should never lose if playing optimally.
        # But checking full game takes too long for a unit test.
        # Let's check a specific state where X can win.
        state = initial_state(3, 3)
        state['board'] = [
            ['X', 'X', None],
            ['O', 'O', None],
            [None, None, None]
        ]
        state['turn'] = 'X'
        
        val, move = minimax(state)
        # X should play (0, 2) to win immediately
        self.assertEqual(move, (0, 2))
        self.assertEqual(val, 1)

    def test_minimax_ab_equivalence(self):
        # Minimax and Alpha-Beta should return same value and move
        state = initial_state(3, 3)
        # Make a few moves to reduce search space
        state = result(state, (1, 1)) # X center
        
        val_mm, move_mm = minimax(state)
        val_ab, move_ab = minimax_ab(state)
        
        self.assertEqual(val_mm, val_ab)
        self.assertEqual(move_mm, move_ab)

    def test_evaluation_function(self):
        state = initial_state(3, 3)
        state['board'] = [
            ['X', 'X', None],
            [None, None, None],
            [None, None, None]
        ]
        # X has 2 in a row, should have positive score
        score = evaluate(state)
        self.assertGreater(score, 0)
        
        state['board'] = [
            ['O', 'O', None],
            [None, None, None],
            [None, None, None]
        ]
        # O has 2 in a row, should have negative score
        score = evaluate(state)
        self.assertLess(score, 0)

def run_tests():
    """Run the unit tests."""
    suite = unittest.TestLoader().loadTestsFromModule(sys.modules[__name__])
    unittest.TextTestRunner(verbosity=2).run(suite)

if __name__ == '__main__':
    unittest.main()
