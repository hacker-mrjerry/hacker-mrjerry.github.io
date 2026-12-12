# DSA Program 28: Check if an undirected graph has a cycle
def has_cycle(graph):
    visited = set()

    def dfs(node, parent):
        visited.add(node)
        for nb in graph[node]:
            if nb not in visited:
                if dfs(nb, node):
                    return True
            elif nb != parent:
                return True
        return False

    for start in graph:
        if start not in visited:
            if dfs(start, -1):
                return True
    return False

line = {0: [1], 1: [0, 2], 2: [1]}
triangle = {0: [1, 2], 1: [0, 2], 2: [0, 1]}
print(has_cycle(line))       # False
print(has_cycle(triangle))   # True
