from collections import deque
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

def dfs(graph, start):
    visited = set()    
    def traverse(node):
        visited.add(node)
        print(node, end=" ")
        for neighbor in graph[node]:
            if neighbor not in visited:
                traverse(neighbor)
    traverse(start)

def bfs(graph, start):
    visited = set([start])
    queue = deque([start])
    def traverse():
        if not queue:
            return
        node = queue.popleft()
        print(node, end=" ")
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
        traverse() # recursive call till queue is not empty
    traverse() # initial call

print("DFS Traversal:")
dfs(graph, 'A')
print("\nBFS Traversal:")
bfs(graph, 'A')