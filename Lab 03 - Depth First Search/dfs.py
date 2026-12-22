"""
LAB 3: Depth-First Search (DFS) Algorithm
Course: IE475 - Artificial Intelligence (IIEE, PCSIR Karachi)
"""

# ---------------------------------------------------------------
# Recursive DFS
# ---------------------------------------------------------------
def dfs_recursive(graph, start, visited=None, order=None):
    if visited is None:
        visited = set()
        order = []
    visited.add(start)
    order.append(start)
    for neighbor in graph.get(start, []):
        if neighbor not in visited:
            dfs_recursive(graph, neighbor, visited, order)
    return order


# ---------------------------------------------------------------
# Iterative DFS using an explicit STACK
# ---------------------------------------------------------------
def dfs_iterative(graph, start):
    visited = set()
    stack = [start]
    order = []
    parent = {start: None}

    while stack:
        node = stack.pop()                 # LIFO - stack
        if node in visited:
            continue
        visited.add(node)
        order.append(node)
        # push neighbours in reverse so they are processed in listed order
        for neighbor in reversed(graph.get(node, [])):
            if neighbor not in visited:
                parent.setdefault(neighbor, node)
                stack.append(neighbor)
    return order, parent


def get_path(parent, goal):
    if goal not in parent:
        return None
    path, node = [], goal
    while node is not None:
        path.append(node)
        node = parent[node]
    return list(reversed(path))


# ---------------------------------------------------------------
# Sample graph (with a cycle + disconnected node)
# ---------------------------------------------------------------
if __name__ == "__main__":
    graph = {
        "A": ["B", "C"],
        "B": ["A", "D", "E"],
        "C": ["A", "F"],
        "D": ["B"],
        "E": ["B", "F"],
        "F": ["C", "E"],
        "G": [],                       # disconnected
    }

    print("GRAPH (adjacency list):")
    for n, nb in graph.items():
        print(f"  {n} -> {', '.join(nb)}")

    print("\n--- Recursive DFS from 'A' ---")
    print("Visited order :", dfs_recursive(graph, "A"))

    print("\n--- Iterative (stack) DFS from 'A' ---")
    order, parent = dfs_iterative(graph, "A")
    print("Visited order :", order)
    print("Path A -> F   :", get_path(parent, "F"))

    print("\n--- DFS on a cyclic graph ---")
    cyclic = {
        1: [2, 3],
        2: [1, 4, 5],
        3: [1, 5],
        4: [2],
        5: [2, 3],
        6: [],                     # disconnected component
    }
    print("Visited order :", dfs_recursive(cyclic, 1))
    print("No node visited twice:",
          len(dfs_recursive(cyclic, 1)) == len(set(dfs_recursive(cyclic, 1))))
    print("Node 6 reachable? :", 6 in dfs_recursive(cyclic, 1))
