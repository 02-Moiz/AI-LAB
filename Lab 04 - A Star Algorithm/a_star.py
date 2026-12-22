"""
LAB 4: A* (A-Star) Algorithm
Course: IE475 - Artificial Intelligence (IIEE, PCSIR Karachi)
"""

import heapq


# ---------------------------------------------------------------
# 2. Graph Representation: adjacency list with edge costs
#    graph[node] = [(neighbour, cost), ...]
# ---------------------------------------------------------------
def heuristic(a, b):
    """3. Admissible heuristic: straight-line (Euclidean) distance when nodes
       are 2D coordinates; returns 0 for non-numeric nodes (still admissible,
       A* then behaves like Dijkstra and stays optimal).
    """
    if isinstance(a, tuple) and isinstance(b, tuple) \
            and all(isinstance(v, (int, float)) for v in a + b):
        return ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** 0.5
    return 0.0


def a_star(graph, start, goal):
    """4. A* using a min-heap priority queue.
       f(n) = g(n) + h(n)
       g(n) = actual cost to reach n
       h(n) = heuristic estimate to goal
    """
    open_list = []
    heapq.heappush(open_list, (heuristic(start, goal), 0.0, start))

    g_cost = {start: 0.0}
    parent = {start: None}
    visited = []
    closed = set()

    while open_list:
        f, g, current = heapq.heappop(open_list)
        if current in closed:
            continue
        closed.add(current)
        visited.append(current)

        if current == goal:               # goal reached - early termination
            break

        for neighbor, step_cost in graph.get(current, []):
            new_g = g + step_cost
            if neighbor not in g_cost or new_g < g_cost[neighbor]:
                g_cost[neighbor] = new_g
                parent[neighbor] = current
                f_new = new_g + heuristic(neighbor, goal)
                heapq.heappush(open_list, (f_new, new_g, neighbor))

    return visited, g_cost, parent


def get_path(parent, goal):
    if goal not in parent:
        return None
    path, node = [], goal
    while node is not None:
        path.append(node)
        node = parent[node]
    return list(reversed(path))


# ---------------------------------------------------------------
# Sample graph (nodes are 2D coordinates)
# ---------------------------------------------------------------
if __name__ == "__main__":
    graph = {
        (0, 0): [((1, 0), 1), ((0, 1), 4)],
        (1, 0): [((0, 0), 1), ((1, 1), 2), ((2, 0), 5)],
        (0, 1): [((0, 0), 4), ((1, 1), 3)],
        (1, 1): [((1, 0), 2), ((0, 1), 3), ((2, 1), 1)],
        (2, 0): [((1, 0), 5), ((2, 1), 2)],
        (2, 1): [((2, 0), 2), ((1, 1), 1), ((3, 1), 4)],
        (3, 1): [((2, 1), 4)],
    }

    start, goal = (0, 0), (3, 1)

    print("A* SEARCH")
    print(f"Start = {start}, Goal = {goal}\n")

    visited, g_cost, parent = a_star(graph, start, goal)

    print("Nodes explored (in order):")
    for i, n in enumerate(visited, 1):
        print(f"  {i}. {n}   h={heuristic(n, goal):.2f}  g={g_cost[n]:.2f}")

    path = get_path(parent, goal)
    print("\nOptimal path :", " -> ".join(str(p) for p in path))
    print(f"Total cost   : {g_cost[goal]:.2f}")

    # --- Validation: compare with a manual/naive Dijkstra-like search ---
    print("\n--- Testing with different terrain costs ---")
    graph2 = {
        "S": [("A", 1), ("B", 4)],
        "A": [("S", 1), ("B", 2), ("C", 5), ("D", 12)],
        "B": [("S", 4), ("A", 2), ("C", 2)],
        "C": [("A", 5), ("B", 2), ("G", 3)],
        "D": [("A", 12), ("G", 2)],
        "G": [],
    }
    v2, g2, p2 = a_star(graph2, "S", "G")
    print("Explored :", v2)
    print("Path     :", get_path(p2, "G"))
    print(f"Cost     : {g2['G']:.1f} (optimal = 8 via S->A->B->C->G)")
