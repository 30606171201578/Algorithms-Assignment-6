# 8-Puzzle Solver Using A* Search

## 1. Objective
The objective is to implement an informed search algorithm that solves the 8-puzzle by finding a minimum-move sequence from an initial board to the goal board.

## 2. Problem Description
The 8-puzzle consists of a 3x3 board, eight numbered tiles, and one blank cell represented by zero. A legal move slides a tile adjacent to the blank into the blank position. The goal is `1 2 3 / 4 5 6 / 7 8 blank`.

## 3. Methodology
The project uses A* search. Each board is a state. A* evaluates a state using `f(n) = g(n) + h(n)`, where `g(n)` is the number of moves already made and `h(n)` is the Manhattan distance heuristic. Manhattan distance sums the horizontal and vertical distances of every numbered tile from its goal position. An inversion-count check rejects unsolvable 3x3 boards before search.

## 4. Implementation
The program is written in Python. A priority queue selects the state with the smallest estimated total cost. The solver stores the best known path cost and a parent reference for each discovered state. It then reconstructs and prints the solution path and move directions.

## 5. Experiments and Results
Five sample boards are included: easy, medium, harder, already solved, and unsolvable. The program was executed on each input. Measured solution length, expanded states, generated states, and execution time are recorded in `results/experiment_results.csv`. The exact test runner output is in `results/test_output.txt`.

The inputs are educational test cases. They are not a real-world dataset. Execution time depends on the computer and may vary.

## 6. Charts and Analysis
`results/expanded_states.png` compares the number of expanded states for solvable test cases. The unsolvable case is rejected by the inversion check before A* starts. The already-solved case requires zero moves.

## 7. Complexity Analysis
A* may require exponential time and memory in the solution depth in the worst case. Its practical performance depends on the heuristic. Manhattan distance is admissible and consistent for the 8-puzzle, so A* returns a minimum-move solution. The implementation stores discovered states, costs, and parent links; therefore memory grows with the number of discovered states.

## 8. Conclusion
The project demonstrates informed search using A*. Manhattan distance guides the search while preserving optimality. The program also validates input, detects unsolvable boards, and displays the complete solution path.

## References
1. Russell, S. and Norvig, P., *Artificial Intelligence: A Modern Approach*, 4th Edition, Pearson, 2021.
2. Python documentation, `heapq`: https://docs.python.org/3/library/heapq.html
