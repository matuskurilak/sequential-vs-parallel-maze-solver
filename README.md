# Maze Solver — Sequential vs. Parallel DFS

A school project for **PPS (Paralelné počítačové systémy)** comparing a sequential DFS maze solver against a parallel DFS solver that splits work across multiple processes.

## How it works

1. **Maze generation** (`maze/generator.py`) — mazes are generated with [mazelib](https://github.com/theJollySin/mazelib)'s Prim's algorithm implementation and stored as boolean numpy grids (`1` = walkable cell, `0` = wall), saved to `.npy` files.
2. **Sequential solver** (`solvers/seq_dfs_solver.py`) — plain iterative DFS from start to end.
3. **Parallel solver** (`solvers/par_dfs_solver.py`) — runs in two phases:
   - a short BFS from the start expands the frontier until there are `num_workers` distinct nodes;
   - each frontier node is then explored concurrently with its own DFS in a separate process (`multiprocessing.Pool`); the first worker to reach the end wins, and its path is joined with the BFS path back to the start.
4. **Benchmark** (`main.py`) — solves each maze size sequentially and in parallel with 2, 4, and 8 workers, printing path length, elapsed time, and speedup vs. the sequential run.

## Project structure

```
.
├── main.py                    # benchmark entry point
├── generate_mazes.py          # generates and saves the maze fixtures
├── maze/
│   └── generator.py           # maze generation / save / load
├── solvers/
│   ├── seq_dfs_solver.py      # sequential DFS
│   └── par_dfs_solver.py      # BFS-frontier + parallel DFS
├── mazes/                     # generated .npy maze files (not tracked in git)
├── LICENSE
└── requirements.txt
```

## Setup

Requires **Python 3.9–3.13** (`mazelib==0.9.16` does not yet support 3.14+).

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
source .venv/bin/activate     # Linux/macOS
pip install -r requirements.txt
```

## Usage

Generate the maze fixtures (100×100, 250×250, 500×500, 1000×1000):

```bash
python generate_mazes.py
```

Run the benchmark:

```bash
python main.py
```

For each maze size this prints the sequential solve time, then the parallel solve time and speedup for 2, 4, and 8 workers.

## Results

Sample run (Windows, Python 3.11):

| Maze      | SEQ time | PAR 2w        | PAR 4w        | PAR 8w        |
|-----------|---------:|---------------|---------------|---------------|
| 100×100   | 0.0129s  | 0.3648s (0.04x) | 0.3147s (0.04x) | 0.4510s (0.03x) |
| 250×250   | 0.0477s  | 0.2899s (0.16x) | 0.3515s (0.14x) | 0.5127s (0.09x) |
| 500×500   | 0.1668s  | 0.4410s (0.38x) | 0.4848s (0.34x) | 0.6373s (0.26x) |
| 1000×1000 | 3.5763s  | 4.0478s (0.88x) | 4.0750s (0.88x) | 4.4437s (0.80x) |

Path length is identical across all variants for a given maze, confirming both solvers find a valid path of the same length.

**The parallel version is slower than sequential at every size tested.** The DFS itself is very cheap per step, so it's dominated by `multiprocessing` overhead: spawning worker processes, pickling the maze grid to each of them, and pool teardown. That fixed cost outweighs the savings from splitting the search, and only shrinks (relatively) as the maze — and thus the sequential baseline — grows. This is a common pitfall with process-based parallelism on fine-grained workloads, and the benchmark table above is the actual evidence for it.

## Notes

- Mazes are stored as odd-sized grids where walls occupy even rows/columns; `start = (1, 1)` and `end = (rows-2, cols-2)`.

## License

MIT — see [LICENSE](LICENSE).
