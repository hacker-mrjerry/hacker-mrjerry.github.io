# DSA Program 27: BFS traversal of a graph
from collections import deque

graph = {0: [1, 2], 1: [0, 2], 2: [0, 1, 3], 3: [2]}

def bfs(start):
    visited = [start]
    queue = deque([start])
    while len(queue) > 0:
        node = queue.popleft()
        for nb in graph[node]:
            if nb not in visited:
                visited.append(nb)
                queue.append(nb)
    return visited

print("BFS order:", bfs(0))     # [0, 1, 2, 3]
