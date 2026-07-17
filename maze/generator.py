# Maze generation using Prim's algorithm via mazelib

from mazelib import Maze
from mazelib.generate.Prims import Prims
import numpy as np
import random

def generate_maze (height, width, seed):
    random.seed(seed)
    maze = Maze(seed)
    maze.generator = Prims(height, width)
    maze.generate()
    grid = (maze.grid == 0).astype(np.uint8)
    start = (1,1)
    end = (grid.shape[0] - 2, grid.shape[1] - 2)
    return grid, start, end

def save_maze(grid, path):
    np.save(path, grid)

def load_maze(path):
    grid = np.load(path)
    start = (1,1)
    end = (grid.shape[0] - 2, grid.shape[1] - 2)
    return grid, start, end
