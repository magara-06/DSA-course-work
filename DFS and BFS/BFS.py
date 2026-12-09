# creating a function for BFS

from collections import deque

def bfs(graph, start):
    
    visited = set()
    queue = deque()
    
    
    visited.add(start)
    queue.append(start)
    
    while queue:
        vertex = queue.popleft()
        
        print(vertex, end="")
        
        for neighbor in graph[vertex]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

graph = {
    "A" : ["B", "C"],
    "B" : ["A", "D","E"],
    "C" : ["A", "F"],
    "D" : ["B"],
    "E" : ["B"],
    "F":["C"]
}

bfs(graph, "A")