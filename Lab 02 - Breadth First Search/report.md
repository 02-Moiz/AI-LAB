# Lab 2 — Breadth-First Search (BFS)

**Course:** IE475: Artificial Intelligence — IIEE (PCSIR), Karachi

## Objective
To implement the Breadth-First Search (BFS) algorithm — a fundamental graph traversal
algorithm used in pathfinding, network analysis and puzzle solving.

## Description
BFS traverses a graph in *breadthward* motion: starting from an arbitrary node it explores
all neighbour nodes at the present depth before moving to nodes at the next level of depth.

## Working Steps (as per manual)
1. Understanding BFS algorithm and its principles.
2. Graph representation — adjacency list.
3. Queue implementation (FIFO) using `collections.deque`.
4. BFS function — start node, queue for nodes to be visited, visited set to avoid revisiting.
5. Visualization — visited order printed in sequence.
6. Testing — graphs with cycles and disconnected components; compared with manual calculation.
7. Optimizations — early termination / parent tracking for shortest path (implemented).

## Implementation — `bfs.py`
- `bfs(graph, start)` → returns visit order, distances and parent map.
- `get_path(parent, goal)` → reconstructs the shortest path.
- Sample graph includes a **cycle** (A-B-E-F-C-A) and a **disconnected node** (G).

## How to Run
```
python bfs.py
```

## Sample Output
```
Visited order : ['A', 'B', 'C', 'D', 'E', 'F']
Distances     : {'A': 0, 'B': 1, 'C': 1, 'D': 2, 'E': 2, 'F': 2}
Shortest path A -> F : ['A', 'C', 'F']
Node 'G' reachable?  : False (disconnected component)
```

## Conclusion
BFS guarantees the shortest path in an unweighted graph; no node is visited more than once
even when cycles exist, and unreachable nodes are correctly identified.
