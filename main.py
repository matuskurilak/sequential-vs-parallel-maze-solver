from maze.generator import load_maze
from solvers.seq_dfs_solver import solve_dfs
from solvers.par_dfs_solver import solve_parallel_dfs
from multiprocessing import freeze_support
import time


def main():
    maze_files = [
        "mazes/maze_100x100.npy",
        "mazes/maze_250x250.npy",
        "mazes/maze_500x500.npy",
        "mazes/maze_1000x1000.npy"
    ]

    for maze_path in maze_files:
        grid, start, end = load_maze(maze_path)

        rows, cols = grid.shape
        rows = (rows - 1) // 2
        cols = (cols - 1) // 2

        t_start_seq = time.perf_counter()
        path_seq = solve_dfs(grid, start, end)
        elapsed_seq = time.perf_counter() - t_start_seq

        print(f"\nMaze {rows}x{cols}")
        print(f"  SEQ  | path: {len(path_seq):6d} steps | time: {elapsed_seq:.4f}s")

        for num_workers in [2, 4, 8]:
            t_start_par = time.perf_counter()
            path_par = solve_parallel_dfs(grid, start, end, num_workers=num_workers)
            elapsed_par = time.perf_counter() - t_start_par
            speedup = elapsed_seq / elapsed_par if elapsed_par > 0 else 0
            print(f"  PAR {num_workers}w | path: {len(path_par):6d} steps | time: {elapsed_par:.4f}s | speedup: {speedup:.2f}x")


if __name__ == "__main__":
    freeze_support()
    main()