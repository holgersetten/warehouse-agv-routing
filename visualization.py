import matplotlib.pyplot as plt


def visualize(warehouse, path=None, title="Warehouse"):
    grid = [
        [0 for _ in range(warehouse.width)]
        for _ in range(warehouse.height)
    ]

    for x, y in warehouse.obstacles:
        grid[y][x] = 1

    fig, ax = plt.subplots()

    ax.imshow(grid, cmap="binary", vmin=0, vmax=1)

    if path:
        x, y = zip(*path)
        ax.plot(x, y, color="blue", linewidth=2)

    ax.scatter(*warehouse.start, color="green", s=100, label="Start")
    ax.scatter(*warehouse.goal, color="red", s=100, label="Goal")

    ax.set_xticks(range(0, warehouse.width, max(1, warehouse.width // 10)))
    ax.set_yticks(range(0, warehouse.height, max(1, warehouse.height // 10)))

    ax.set_title(title)
    ax.legend()

    plt.show()