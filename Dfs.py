graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

def dfs(node, target, visited):
    print(node)

    if node == target:
        return True

    visited.append(node)

    for neighbor in graph[node]:
        if neighbor not in visited:
            if dfs(neighbor, target, visited):
                return True

    return False

visited = []

if dfs('A', 'D', visited):
    print("Target Found")
else:
    print("Target Not Found")