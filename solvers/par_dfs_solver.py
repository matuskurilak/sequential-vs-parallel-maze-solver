from solvers.seq_dfs_solver import get_neighbours, reconstruct_path
from multiprocessing import Pool

def bfs_frontier(grid, start, num_frontiers):
    parent = {start: None}
    visited = {start}
    current_level = [start]

    while len(current_level) < num_frontiers:
        next_level = []
        for node in current_level:
            for n in get_neighbours(grid, node[0], node[1]):
                if n not in visited:
                    visited.add(n)
                    parent[n] = node
                    next_level.append(n)
        if not next_level:
            break
        current_level = next_level

    return current_level, parent, visited

def worker_dfs_frontier(args):
    grid, frontier_node, bfs_visited, end = args
    parent = {frontier_node: None}
    visited = set(bfs_visited)
    stack = [frontier_node]

    while stack:
        curr = stack.pop()
        if curr == end:
            return reconstruct_path(parent, end)
        for n in get_neighbours(grid, curr[0], curr[1]):
            if n not in visited:
                visited.add(n)
                parent[n] = curr
                stack.append(n)

    return None


def solve_parallel_dfs(grid, start, end, num_workers):
    # 1. BFS frontier - find num_workers start nodes for workers
    frontier_nodes, bfs_parent, bfs_visited = bfs_frontier(grid, start, num_workers)
    
    # 2. args for each frontier
    args = [(grid, fn, bfs_visited, end) for fn in frontier_nodes]

    # 3. run workers, return first result
    with Pool(processes=num_workers) as pool:
        for dfs_path in pool.imap_unordered(worker_dfs_frontier, args):
            if dfs_path is not None:
                pool.terminate()
                # 4. join paths
                frontier_node = dfs_path[0]
                bfs_path = reconstruct_path(bfs_parent, frontier_node)
                return bfs_path + dfs_path[1:]  # [1:] to prevent frontier_node duplication
    return None