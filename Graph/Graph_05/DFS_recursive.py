def dfs_recursive(graph, node, visited=None):
    if visited is None:
        visited = set()
    
    visited.add(node)   # 1. Mark this node as seen
    print(node, end=" ")   # 2. "Process" it (here, just print it)

    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs_recursive(graph, neighbor, visited)   # 3. Go deeper
    
    return visited

graph = {
    "A": ["B", "C"], "B": ["A", "D", "E"], "C": ["A", "F", "G"], "D": ["B"], "E": ["B", "F"], "F": ["C", "E"], "G": ["C"]
}

dfs_recursive(graph, "A")
# Output: A B D E F C G