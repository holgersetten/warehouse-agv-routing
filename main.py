from warehouse import Warehouse
from search import bfs, gbfs, astar
from visualization import visualize
from time import perf_counter

warehouse = Warehouse(
    width=10,
    height=10,
    density=0.2,
    seed=42
)

warehouse.display()

bfs_result = bfs(warehouse)
gbfs_result = gbfs(warehouse)
astar_result = astar(warehouse)

algorithms = {
    "BFS" : bfs,
    "GBFS" : gbfs,
    "A*" : astar
}

for name, algorithm in algorithms.items():
    start_time = perf_counter()

    result = algorithm(warehouse)

    end_time = perf_counter()

    result["execution_time_ms"] = (end_time - start_time) * 1000

    print(f"\n{name}")

    for key, value in result.items():
        if key != "path":
            print(f"{key}:{value}")

    visualize(
        warehouse,
        result["path"],
        title=f"{name}: {result['status']}"
    )
