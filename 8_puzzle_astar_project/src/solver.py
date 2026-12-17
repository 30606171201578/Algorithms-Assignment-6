"""8-Puzzle solver using A* search and Manhattan distance."""
from heapq import heappush, heappop
from itertools import count
import argparse

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)
GOAL_POS = {tile: divmod(i, 3) for i, tile in enumerate(GOAL)}

def validate(board):
    board = tuple(board)
    if len(board) != 9 or set(board) != set(range(9)):
        raise ValueError("Board must contain each number 0..8 exactly once.")
    return board

def inversions(board):
    a = [x for x in board if x != 0]
    return sum(a[i] > a[j] for i in range(len(a)) for j in range(i + 1, len(a)))

def is_solvable(board):
    return inversions(validate(board)) % 2 == 0

def manhattan(board):
    total = 0
    for i, tile in enumerate(board):
        if tile:
            r, c = divmod(i, 3)
            gr, gc = GOAL_POS[tile]
            total += abs(r-gr) + abs(c-gc)
    return total

def neighbors(board):
    z = board.index(0)
    r, c = divmod(z, 3)
    for dr, dc, name in [(-1,0,"Up"),(1,0,"Down"),(0,-1,"Left"),(0,1,"Right")]:
        nr, nc = r+dr, c+dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            j = nr*3+nc
            b = list(board)
            b[z], b[j] = b[j], b[z]
            yield tuple(b), name

def solve(start):
    start = validate(start)
    if not is_solvable(start):
        return {"solvable":False,"path":[],"moves":[],"cost":None,"expanded":0,"generated":0}
    serial = count()
    heap = [(manhattan(start), 0, next(serial), start)]
    best = {start:0}
    parent = {start:None}
    move_to = {}
    expanded = 0
    generated = 1
    while heap:
        _, g, _, cur = heappop(heap)
        if g != best.get(cur):
            continue
        if cur == GOAL:
            path, moves = [], []
            node = cur
            while node is not None:
                path.append(node)
                if parent[node] is not None:
                    moves.append(move_to[node])
                node = parent[node]
            path.reverse(); moves.reverse()
            return {"solvable":True,"path":path,"moves":moves,"cost":len(moves),
                    "expanded":expanded,"generated":generated}
        expanded += 1
        for nxt, direction in neighbors(cur):
            ng = g+1
            if ng < best.get(nxt, float('inf')):
                best[nxt] = ng
                parent[nxt] = cur
                move_to[nxt] = direction
                heappush(heap, (ng+manhattan(nxt), ng, next(serial), nxt))
                generated += 1
    return {"solvable":False,"path":[],"moves":[],"cost":None,"expanded":expanded,"generated":generated}

def show(board):
    return "\n".join(" ".join("_" if x == 0 else str(x) for x in board[r*3:r*3+3]) for r in range(3))

def main():
    p = argparse.ArgumentParser(description="Solve the 8-puzzle using A* search.")
    p.add_argument("--board", nargs=9, type=int, default=[1,2,3,4,0,6,7,5,8],
                   help="Nine values; use 0 for the blank tile.")
    args = p.parse_args()
    try:
        result = solve(args.board)
    except ValueError as e:
        p.error(str(e))
    if not result["solvable"]:
        print("This puzzle is not solvable.")
        return
    print("Initial board:\n" + show(result["path"][0]))
    print("\nSolution moves:", " -> ".join(result["moves"]) if result["moves"] else "Already solved")
    print("Minimum number of moves:", result["cost"])
    for i, board in enumerate(result["path"]):
        print(f"\nStep {i}:\n{show(board)}")
    print(f"\nExpanded states: {result['expanded']}\nGenerated states: {result['generated']}")

if __name__ == '__main__':
    main()
