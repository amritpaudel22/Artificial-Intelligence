graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

heuristic = {
    'A': 2,
    'B': 3,
    'C': 1,
    'D': 4,
    'E': 2,
    'F': 0
}

def gbfs(start, target):
    visited = []
    queue = [start]
    traversal = []

    while queue:
        queue.sort(key=lambda x: heuristic[x])
        node = queue.pop(0)

        if node in visited:
            continue

        visited.append(node)
        traversal.append(node)

        if node == target:
            print("GBFS Traversal:", " -> ".join(traversal))
            print("Target Found:", target)
            return True

        for neighbor in graph[node]:
            if neighbor not in visited:
                queue.append(neighbor)

    print("GBFS Traversal:", " -> ".join(traversal))
    print("Target Not Found")
    return False

gbfs('A', 'F')