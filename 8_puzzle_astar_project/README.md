# 8-Puzzle Solver Using A* Search

## Objective
Solve the 3x3 8-puzzle by finding a minimum-move sequence. Tile `0` represents the blank cell.

## Requirements
- Python 3.10 or newer
- No external packages are required.

## Run on Windows 11
1. Install Python from https://www.python.org/downloads/ and enable **Add Python to PATH**.
2. Extract this ZIP file.
3. Open PowerShell in the `8_puzzle_astar_project` folder.
4. Run the default example: `py src\solver.py`
5. Run a custom board: `py src\solver.py --board 1 2 3 4 0 6 7 5 8`
6. Run tests: `py -m unittest discover -s tests -v`

## Algorithm
A* evaluates each state using `f(n) = g(n) + h(n)`. `g(n)` is the number of moves so far. `h(n)` is the Manhattan distance: the sum of each numbered tile's horizontal and vertical distance from its goal cell. A priority queue expands the state with the lowest estimated total cost. A parent map reconstructs the solution.

For a 3x3 board, the puzzle is solvable exactly when the inversion count (excluding blank 0) is even. The solver checks this before search.

## Data
`data/puzzles.csv` contains the small educational test set used for the recorded experiments. These are sample test cases, not real-world data.
