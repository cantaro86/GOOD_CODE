from collections import deque


def DFS(graph: list, v: int = 0, look: set = None):
    if look is None:
        look = set()

    if v not in look:
        print(v, end=" ")
        look.add(v)

    for neighbour in graph[v]:
        DFS(graph, neighbour, look)


def dfs_stack(graph, start=0):
    visited = set()
    stack = [start]

    while stack:
        node = stack.pop()

        if node not in visited:
            print(node, end=" ")
            visited.add(node)

            for neighbor in reversed(graph[node]):
                if neighbor not in visited:
                    stack.append(neighbor)


def bfs_queue(graph, start=0):
    visited = set()
    queue = deque([start])

    while queue:
        node = queue.popleft()

        if node not in visited:
            print(node, end=" ")
            visited.add(node)

            for neighbor in graph[node]:
                if neighbor not in visited:
                    queue.append(neighbor)


graph = [[1, 2, 3], [4, 5], [4, 6], [6], [7], [], [7], []]

DFS(graph)
print()
dfs_stack(graph)
print()
bfs_queue(graph)
