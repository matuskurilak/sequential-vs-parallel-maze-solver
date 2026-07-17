import os
from maze.generator import generate_maze, save_maze

mazes = [
    # batch 1 - male
    (100, 100, 2),
    (250, 250, 3),
    (500, 500, 4),
    # batch 2 - velke
    (1000, 1000, 5)
    #(2500, 2500, 6)
    #(5000, 5000, 7)
]

os.makedirs("mazes", exist_ok=True)

for height, width, seed in mazes:
    print(f"Generating {height}x{width}...")
    grid, _, _ = generate_maze(height, width, seed)
    save_maze(grid, f"mazes/maze_{height}x{width}")
    print(f"Saved.")