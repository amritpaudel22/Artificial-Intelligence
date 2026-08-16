graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

def bfs(start, target):
    visited = [start]
    queue = [start]

    while queue:
        node = queue.pop(0)
        print(node)

        if node == target:
            print("Target Found")
            return True

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.append(neighbor)
                queue.append(neighbor)

    print("Target Not Found")
    return False

bfs('A', 'D')