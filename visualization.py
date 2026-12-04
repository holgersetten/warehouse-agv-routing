import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap

from config import ALGORITHMS, IMG_DIR

# --- COLOR CODES ---
# WHITE = free cell
# BLACK = obstacle
# LIGHTBLUE = expanded node
# DARK BLUE = final route


# draws the warehouse on an existing axis
def draw_warehouse(ax, warehouse, path=None, expanded_states=None, title="Warehouse"):

    grid = [
        [0 for _ in range(warehouse.width)]
        for _ in range(warehouse.height)
    ]

    for x, y in warehouse.obstacles:
        grid[y][x] = 1

    if expanded_states:
        for x, y in expanded_states:
            grid[y][x] = 2

    cmap = ListedColormap(["white", "black", "lightblue"])

    ax.imshow(grid, cmap=cmap, vmin=0, vmax=2)

    if path:
        x, y = zip(*path)
        ax.plot(x, y, color="blue", linewidth=2)

    ax.scatter(*warehouse.start, color="green", s=100, label="Start")
    ax.scatter(*warehouse.goal, color="red", s=100, label="Goal")

    ax.set_xticks(range(0, warehouse.width, max(1, warehouse.width // 10)))
    ax.set_yticks(range(0, warehouse.height, max(1, warehouse.height // 10)))

    ax.set_title(title)
    ax.legend()


# shows one single warehouse
def visualize(warehouse, path=None, title="Warehouse"):
    fig, ax = plt.subplots()
    draw_warehouse(ax, warehouse, path, title=title)
    plt.show()
    plt.close(fig)


# compares all algorithms on the same warehouse
def visualize_comparison(warehouse):
    fig, axes = plt.subplots(
        1, len(ALGORITHMS),
        figsize=(5 * len(ALGORITHMS), 5),
        squeeze=False
    )

    for ax, (name, algorithm) in zip(axes[0], ALGORITHMS.items()):
        result = algorithm(warehouse, track_expanded=True)

        title = (
            f"{name}\n"
            f"Path length: {result['path_length']}\n"
            f"Expanded nodes: {result['expanded_nodes']}"
        )

        draw_warehouse(
            ax,
            warehouse,
            path=result["path"],
            expanded_states=result["expanded_states"],
            title=title
        )

    fig.suptitle("Comparison of search algorithms")

    IMG_DIR.mkdir(parents=True, exist_ok=True)
    fig.tight_layout()
    fig.savefig(IMG_DIR / "search_comparison.png", dpi=300)

    plt.show()
    plt.close(fig)