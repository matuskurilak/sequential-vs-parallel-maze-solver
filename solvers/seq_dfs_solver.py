def get_neighbours(grid, row, col):
    rows, cols = grid.shape
    neighbours = []
    if (row - 1 >= 0 and grid[row-1][col] == 1): #hore
        neighbours.append((row-1, col))
    if (row + 1 < rows and grid[row+1][col] == 1): #dole
        neighbours.append((row+1, col))
    if (col - 1 >= 0 and grid[row][col-1] == 1): #vlavo
        neighbours.append((row, col-1))
    if (col + 1 < cols and grid[row][col+1] == 1): #vpravo
        neighbours.append((row, col+1))
    return neighbours

def reconstruct_path(parent, end):
    path = []
    current = end
    while (current is not None):
        path.append(current)
        current = parent[current]
    path.reverse()
    return path

def solve_dfs(grid, start, end):
    stack = [start]
    visited = {start}
    parent = {start: None}

    while (stack):
        curr = stack.pop()
        if (curr == end):
            path = reconstruct_path(parent, end)
            return path
        for neighbour in get_neighbours(grid, curr[0], curr[1]):
            if neighbour not in visited:
                visited.add(neighbour)
                parent[neighbour] = curr
                stack.append(neighbour)
    
    return None