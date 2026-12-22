# Lab 3 — Depth-First Search (DFS)

**Course:** IE475: Artificial Intelligence — IIEE (PCSIR), Karachi

## Objective
To implement the Depth-First Search (DFS) algorithm — a graph traversal algorithm that
explores as far as possible along each branch before backtracking.

## Description
Starting at a root node, DFS moves depthward through the graph, backtracking only when it
hits a dead end. Implemented both recursively and iteratively (explicit stack).

## Working Steps (as per manual)
1. Understanding DFS algorithm and principles.
2. Graph representation — adjacency list.
3. DFS function using **recursion** and a **stack**; visited marking to avoid revisiting.
4. Visualization — visited order printed.
5. Testing — graphs with cycles and disconnected components; compared with manual calculations.
6. Optimizations — iterative version with parent tracking for path reconstruction.

## Implementation — `dfs.py`
- `dfs_recursive(graph, start)` — recursive implementation.
- `dfs_iterative(graph, start)` — stack-based implementation, returns parents for path finding.
- `get_path(parent, goal)` — path reconstruction.
- Sample graph contains a cycle (A-B-E-F-C-A) and disconnected node G.

## How to Run
```
python dfs.py
```

## Sample Output
```
--- Recursive DFS from 'A' ---
Visited order : ['A', 'B', 'D', 'E', 'F', 'C']
--- Iterative (stack) DFS from 'A' ---
Path A -> F   : ['A', 'B', 'E', 'F']
Node 6 reachable? : False
```

## Conclusion
DFS visits every reachable node exactly once even in cyclic graphs, explores deep branches
first, and correctly ignores disconnected components. Recursive and iterative versions
produce valid (though not identical) traversal orders.
