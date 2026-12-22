def dfs(graph,reward,start):
    stack = [start]
    visited = set()
    total=0
    while stack:
        node = stack.pop()
        if node not in visited:
            visited.add(node)
            total+=reward[node];
            print("Visited:",node,"Reward:",reward[node],"Total Reward:",total)
            for neighbor in graph[node]:
                if neighbor not in visited:
                    stack.append(neighbor)
    return total
print("Total reward:", dfs({0:[1,2],1:[3,4],2:[5,6],3:[],4:[],5:[],6:[]},{0:5,1:10,2:15,3:20,4:25,5:30,6:35},0))