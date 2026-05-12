import heapq  # for priority queue (gives min-heap)
graph = {
    'A': [('B', 1), ('C', 3)],
    'B': [('A', 1), ('D', 3), ('E', 1)],
    'C': [('A', 3), ('F', 5)],
    'D': [('B', 3)],
    'E': [('B', 1), ('F', 2)],
    'F': [('C', 5), ('E', 2)]
}

heuristic = { # Heuristic values (estimated cost to reach goal)
    'A': 6,
    'B': 4,
    'C': 4,
    'D': 3,
    'E': 2,
    'F': 0   # goal node has 0 heuristic
}

def a_star(graph, start, goal): #tc O(E log V)
    open_list = []     # Priority queue stores (f_cost, node)

    heapq.heappush(open_list, (0, start))
    
    g_cost = {node: float('inf') for node in graph} # g_cost: dict for storing actual cost from start
    
    g_cost[start] = 0 # distance from start to itself is 0
    
    parent = {start: None} # To reconstruct path

    while open_list:
        _, current = heapq.heappop(open_list)    # Get node with lowest f = g + h

        if current == goal:     # If goal reached, reconstruct path
        
            path = []
        
            while current is not None:
        
                path.append(current)
        
                current = parent[current]
        
            return path[::-1]  # reverse path
        
        for neighbor, cost in graph[current]: # Explore neighbors
        
            new_g = g_cost[current] + cost
        
            if new_g < g_cost[neighbor]:   # If better path found
        
                g_cost[neighbor] = new_g
        
                f_cost = new_g + heuristic[neighbor]
        
                heapq.heappush(open_list, (f_cost, neighbor))
        
                parent[neighbor] = current

    return None  # no path found

path = a_star(graph, 'A', 'F')

print("Optimal Path:", path)