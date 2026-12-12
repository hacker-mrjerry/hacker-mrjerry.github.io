# DSA Program 41: In-degree and out-degree of all vertices (directed graph)
edges = [(0, 1), (0, 2), (1, 2), (2, 0), (2, 3)]
vertices = [0, 1, 2, 3]
in_deg = {v: 0 for v in vertices}
out_deg = {v: 0 for v in vertices}
for u, v in edges:
    out_deg[u] = out_deg[u] + 1
    in_deg[v] = in_deg[v] + 1
for v in vertices:
    print("Vertex", v, "in =", in_deg[v], "out =", out_deg[v])
