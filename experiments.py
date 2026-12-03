import csv
import random

from time import perf_counter
from statistics import median

from warehouse import Warehouse
from search import bfs, gbfs, astar

SIZES = [20, 50, 100]
DENSITIES = [0.0, 0.1, 0.2, 0.3, 0.4]
NUM_SEEDS = 100
SHUFFLE_SEED = 42
REPETITIONS = 10

ALGORITHMS = {
    "BFS" : bfs,
    "GBFS" : gbfs,
    "A*" : astar
}

def run_experiments():
    results = []
    rng = random.Random(SHUFFLE_SEED)

    for size in SIZES:
        for density in DENSITIES:
            print(f"Running: {size}x{size}, density={density}")

            for seed in range(NUM_SEEDS):
                warehouse = Warehouse(
                    width=size,
                    height=size,
                    density=density,
                    seed=seed
                )

                timings = {
                    name: [] for name in ALGORITHMS
                }

                search_results = {}

                for _ in range(REPETITIONS):
                    order = list(ALGORITHMS.items())
                    rng.shuffle(order)

                    for name, algorithm in order:
                        start_time = perf_counter()
                        result = algorithm(warehouse)
                        end_time = perf_counter()

                        elapsed = (end_time - start_time) * 1000

                        timings[name].append(elapsed)
                        search_results[name] = result

                for name in ALGORITHMS:
                    result = search_results[name]

                    results.append({
                        "algorithm": name,
                        "width": size,
                        "height": size,
                        "density": density,
                        "seed": seed,
                        "status": result["status"],
                        "path_length": result["path_length"],
                        "expanded_nodes": result["expanded_nodes"],
                        "peak_frontier_size": result["peak_frontier_size"],
                        "execution_time_ms": median(timings[name]),
                        "repetitions": REPETITIONS
                    })

    return results

def save_results(results):
    with open("results.csv", "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=results[0].keys()
        )

        writer.writeheader()
        writer.writerows(results)

if __name__ == "__main__":
    results = run_experiments()
    save_results(results)

    print(f"Completed {len(results) * REPETITIONS} experiments.")
    print(f"Saved {len(results)} rows to results.csv")