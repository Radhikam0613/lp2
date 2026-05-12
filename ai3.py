import heapq
graph = { # adjacency list
    'A': [('B', 2), ('C', 3)],
    'B': [('A', 2), ('C', 1), ('D', 1), ('E', 4)],
    'C': [('A', 3), ('B', 1), ('F', 5)],
    'D': [('B', 1)],
    'E': [('B', 4), ('F', 2)],
    'F': [('C', 5), ('E', 2)]
}

def prim(graph, start): # tc O(E log V)
    visited, mst, cost = set(), [], 0
    pq = [(0, start, None)] # (weight, node, parent) weight stored first for min heap working
    while pq:
        w, node, parent = heapq.heappop(pq) # Removes smallest weight edge from heap
        if node in visited: # to prevent duplicates
            continue
        visited.add(node) # mark the node as visited
        cost += w # add weight to cost
        if parent: # to skip first node with no parent
            mst.append((parent, node, w)) # parent store first for parent - child reln display

        for neigh, wt in graph[node]:
            if neigh  not in visited:
                heapq.heappush(pq, (wt, neigh, node)) 

    return mst, cost


mst, cost = prim(graph, 'A') # stores result in global var
print("Edges:")
for u, v, w in mst:
    print(u, "-", v, ":", w)
print("Total Cost:", cost)