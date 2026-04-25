import heapq
graph = {
    'A': [('B', 2), ('C', 3)],
    'B': [('A', 2), ('C', 1), ('D', 1), ('E', 4)],
    'C': [('A', 3), ('B', 1), ('F', 5)],
    'D': [('B', 1)],
    'E': [('B', 4), ('F', 2)],
    'F': [('C', 5), ('E', 2)]
}

def prim(graph, start):
    visited, mst, cost = set(), [], 0
    pq = [(0, start, None)]
    while pq:
        w, node, parent = heapq.heappop(pq)
        if node in visited:
            continue
        visited.add(node)
        cost += w
        if parent:
            mst.append((parent, node, w))

        for n, wt in graph[node]:
            if n not in visited:
                heapq.heappush(pq, (wt, n, node))

    return mst, cost


mst, cost = prim(graph, 'A') # stores result in global var
print("Edges:")
for u, v, w in mst:
    print(u, "-", v, ":", w)
print("Total Cost:", cost)