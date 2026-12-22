# Lab 4 — A* (A-Star) Algorithm

**Course:** IE475: Artificial Intelligence — IIEE (PCSIR), Karachi

## Objective
To implement the A* pathfinding algorithm which finds the shortest path while considering
both the cost of the path and a heuristic estimate of the remaining cost to the goal.

## Description
A* combines **Dijkstra's algorithm** with **greedy best-first search**. It keeps a priority
queue of nodes and always expands the node minimising `f(n) = g(n) + h(n)`, where
`g(n)` = actual cost from start and `h(n)` = estimated cost to the goal.

## Working Steps (as per manual)
1. Understanding A* and its heuristic function.
2. Graph representation — adjacency list with edge weights.
3. **Heuristic function** — Euclidean distance (admissible: never overestimates).
4. **A* implementation** — min-heap priority queue, record of actual cost per node.
5. Visualization — nodes printed in exploration order.
6. Testing — graphs with varying terrain costs; compared with manual calculation.
7. Optimizations — early termination when the goal is popped from the queue.

## Implementation — `a_star.py`
- `heuristic(a, b)` — admissible Euclidean heuristic.
- `a_star(graph, start, goal)` — returns exploration order, `g` costs and parents.
- `get_path(parent, goal)` — reconstructs the optimal path.
- Tested on two graphs including varying terrain costs.

## How to Run
```
python a_star.py
```

## Sample Output
```
Nodes explored (in order):
  1. (0, 0)   h=3.16  g=0.00
  ...
Optimal path : (0, 0) -> (1, 0) -> (1, 1) -> (2, 1) -> (3, 1)
Total cost   : 5.00
Path     : ['S', 'A', 'B', 'C', 'G']
Cost     : 7 (optimal = 7 via S->A->B->C->G)
```

## Conclusion
A* returns the optimal path at lower cost than blind search because the admissible heuristic
guides it toward the goal while `g(n)` guarantees optimality. Results matched manual
calculations on both test graphs.
