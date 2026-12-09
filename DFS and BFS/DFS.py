# the graph adjancency list
graph = {
    "A" : ["B", "C"],
    "B" : ["A", "D","E"],
    "C" : ["A", "F"],
    "D" : ["B"],
    "E" : ["B"],
    "F":["C"]
}

# writing down the DFS function
def dfs(graph, vertex, visited):
    
    visited.add(vertex)
    
    print(vertex, end=" ")
    
    for neighbor in graph[vertex]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited)
            
visited = set()

dfs(graph, "A", visited)