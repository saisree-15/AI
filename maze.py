def puzzle_sol(maze,start,goal):
    from collections import deque
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    queue = [start]
    visited = [start]
    parent = {}
    while queue:
        current = queue.pop(0)
        if current == goal:
            break
        r,c=current
        for dr,dc in directions:
            nr=r + dr
            nc=c + dc
            if (0 <= nr < len(maze) and 
                0 <= nc < len(maze[0]) and 
                maze[nr][nc] == 0 and 
                (nr, nc) not in visited):
                visited.append((nr, nc))
                parent[(nr, nc)] = current
                queue.append((nr, nc))
        if goal in visited:
            path = []
            current = goal
            while current != start:
                path.append(current)
                current = parent[current]
            path.append(start)    
            return path[::-1] 
    return []
path = puzzle_sol([[0, 0, 1, 0, 0],[0, 0, 1, 0, 1],[1,0, 0, 0, 0],[1,1,1,0,1],[0,0,0,0,0]],(0,0),(4,4))
if path == []:
    print("No path found")
else:
    print(path)
    print("Path length",len(path)-1);
