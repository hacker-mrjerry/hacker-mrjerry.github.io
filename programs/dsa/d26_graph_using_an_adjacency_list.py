# DSA Program 26: Graph using an adjacency list
graph = {}

def add_edge(u, v):
    graph.setdefault(u, []).append(v)
    graph.setdefault(v, []).append(u)

add_edge(0, 1)
add_edge(0, 2)
add_edge(1, 2)
add_edge(2, 3)

for vertex in graph:
    print(vertex, "->", graph[vertex])
