from search import bfs, gbfs, astar
from pathlib import Path

GRID_SIZES = [20, 50, 100]
DENSITIES = [0, 0.1, 0.2, 0.3, 0.4]
SEEDS = range(100)
REPETITIONS = 10
SHUFFLE_SEED = 42

BASE_DIR = Path(__file__).resolve().parent

RESULTS_DIR = BASE_DIR / "results"
RESULTS_PATH = RESULTS_DIR / "results.csv"
IMG_DIR = BASE_DIR / "docs" / "img"

ALGORITHMS = {
    "BFS" : bfs,
    "GBFS" : gbfs,
    "A*" : astar
}