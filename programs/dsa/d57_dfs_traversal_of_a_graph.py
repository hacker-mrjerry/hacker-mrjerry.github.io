# DSA Program 57: DFS traversal of a graph
graph = {0: [1, 2], 1: [0, 3], 2: [0], 3: [1]}

def dfs(node, visited):
    visited.append(node)
    for nb in graph[node]:
        if nb not in visited:
            dfs(nb, visited)
    return visited

print("DFS order:", dfs(0, []))     # [0, 1, 3, 2]
