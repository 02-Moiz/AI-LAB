"""
LAB 2: Breadth-First Search (BFS) Algorithm
Course: IE475 - Artificial Intelligence (IIEE, PCSIR Karachi)
"""

from collections import deque


# ---------------------------------------------------------------
# 2. Graph Representation: adjacency list
# ---------------------------------------------------------------
def bfs(graph, start):
    """Returns (visited_order, distance_dict, parent_dict)."""
    visited = set()
    queue = deque([start])          # 3. Queue (FIFO)
    parent = {start: None}
    distance = {start: 0}
    order = []

    while queue:
        node = queue.popleft()      # dequeue
        if node in visited:
            continue
        visited.add(node)           # mark visited
        order.append(node)

        for neighbor in graph.get(node, []):
            if neighbor not in visited and neighbor not in parent:
                parent[neighbor] = node
                distance[neighbor] = distance[node] + 1
                queue.append(neighbor)   # enqueue

    return order, distance, parent


def get_path(parent, goal):
    """Reconstruct path start -> goal from the parent dictionary."""
    if goal not in parent:
        return None
    path = []
    node = goal
    while node is not None:
        path.append(node)
        node = parent[node]
    return list(reversed(path))


def print_graph(graph):
    for node, neighbors in graph.items():
        print(f"  {node} -> {', '.join(neighbors)}")


# ---------------------------------------------------------------
# Sample graph (undirected, with a cycle and a disconnected node)
# ---------------------------------------------------------------
if __name__ == "__main__":
    graph = {
        "A": ["B", "C"],
        "B": ["A", "D", "E"],
        "C": ["A", "F"],
        "D": ["B"],
        "E": ["B", "F"],
        "F": ["C", "E"],
        "G": [],                    # disconnected component
    }

    print("GRAPH (adjacency list):")
    print_graph(graph)

    print("\n--- BFS Traversal from 'A' ---")
    order, dist, parent = bfs(graph, "A")
    print("Visited order :", order)
    print("Distances     :", dist)
    print("Parents       :", parent)

    print("\nShortest path A -> F :", get_path(parent, "F"))
    print("Shortest path A -> D :", get_path(parent, "D"))
    print("Node 'G' reachable?  :", "G" in dist, "(disconnected component)")

    # --- Testing on a graph WITH cycles & disconnected parts ---
    print("\n--- BFS on a cyclic graph ---")
    cyclic = {
        1: [2, 3],
        2: [1, 4, 5],
        3: [1, 5],
        4: [2],
        5: [2, 3],
        6: [],            # disconnected
    }
    order2, dist2, _ = bfs(cyclic, 1)
    print("Visited order :", order2)
    print("Distances     :", dist2)
    print("Validates that no node is visited twice:", len(order2) == len(set(order2)))
