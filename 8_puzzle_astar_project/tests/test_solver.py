import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from solver import GOAL, solve, is_solvable, manhattan, validate

class SolverTests(unittest.TestCase):
    def test_goal(self):
        r=solve(GOAL); self.assertTrue(r['solvable']); self.assertEqual(r['cost'],0)
    def test_easy_two_moves(self):
        r=solve((1,2,3,4,0,6,7,5,8)); self.assertEqual(r['cost'],2); self.assertEqual(r['path'][-1],GOAL)
    def test_unsolvable(self):
        b=(1,2,3,4,5,6,8,7,0); self.assertFalse(is_solvable(b)); self.assertFalse(solve(b)['solvable'])
    def test_invalid(self):
        with self.assertRaises(ValueError): validate((1,2,3,4,5,6,7,8,8))
    def test_goal_heuristic(self): self.assertEqual(manhattan(GOAL),0)

if __name__ == '__main__': unittest.main()
