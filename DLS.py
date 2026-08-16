graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

def dls(node, target, depth, visited):
    print(node)

    if node == target:
        print("Target Found")
        return True

    if depth == 0:
        return False

    visited.append(node)

    for neighbor in graph[node]:
        if neighbor not in visited:
            if dls(neighbor, target, depth - 1, visited):
                return True

    return False

visited = []

dls('A', 'F', 2, visited)