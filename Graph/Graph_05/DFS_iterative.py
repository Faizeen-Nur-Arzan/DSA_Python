def dfs_iterative(graph, start):
    visited = set()
    stack = [start]

    while stack:
        node = stack.pop()   # take the most recently added node
        if node not in visited:
            visited.add(node)
            print(node, end=" ")

            # reversed() keeps left-to-right order identical to the recursive version, since the stack flips the order back
            for neighbor in reversed(graph[node]):
                if neighbor not in visited:
                    stack.append(neighbor)
    
    return visited

graph = {
    "A": ["B", "C"], "B": ["A", "D", "E"], "C": ["A", "F", "G"], "D": ["B"], "E": ["B", "F"], "F": ["C", "E"], "G": ["C"]
}

dfs_iterative(graph, "A")
# Output: A B D E F C G (same order as rhe recursive version)