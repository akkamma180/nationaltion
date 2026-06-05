graph={
      '5' : ['3','7'],
      '3' : ['2','4'],
      '7' : ['8'],
      '2' : [],
      '4' : ['8'],
      '8' : []
      }
print("given graph is")
print(graph)
def dfs(graph,source):
    stack=list()
    visited=list()
    stack.append(source)
    visited.append(source)
    while stack:
        vertex=stack.pop()
        print(vertex,end="->")
        for u in graph [vertex]:
            if u not in visited:
                stack.append(u)
                visited.append(u)
print("traversal is:")
dfs(graph,'5') 
                
                