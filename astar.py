graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('D', 3), ('E', 5)],
    'C': [('F', 2)],
    'D': [],
    'E': [],
    'F': []
}

heuristic = {
    'A': 6,
    'B': 4,
    'C': 2,
    'D': 4,
    'E': 2,
    'F': 0
}

def a_star(start, goal):

    open_list = []
    visited = []

    open_list.append((start, 0))

    while len(open_list) > 0:

        best = open_list[0]

        for item in open_list:

            node = item[0]
            g = item[1]

            best_node = best[0]
            best_g = best[1]

            if g + heuristic[node] < best_g + heuristic[best_node]:
                best = item

        open_list.remove(best)

        node = best[0]
        g = best[1]

        print(node)

        if node == goal:
            print("Goal Found")
            print("Total Cost =", g)
            return

        visited.append(node)

        for neighbor, cost in graph[node]:

            if neighbor not in visited:
                open_list.append((neighbor, g + cost))

    print("Goal Not Found")

a_star('A', 'F')