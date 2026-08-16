graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

def dls(node, target, depth, visited):
    print(node, end=" ")

    if node == target:
        return True

    if depth == 0:
        return False

    visited.append(node)

    for neighbor in graph[node]:
        if neighbor not in visited:
            if dls(neighbor, target, depth - 1, visited):
                return True

    return False

def ids(start, target):
    depth = 0

    while True:
        print("\nDepth Limit:", depth)
        visited = []

        if dls(start, target, depth, visited):
            print("\nTarget Found")
            return True

        depth += 1

ids('A', 'F')