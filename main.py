from visualization import visualize, visualize_comparison

from warehouse import Warehouse
from visualization import visualize_comparison


def main():
    warehouse = Warehouse(
        width=20,
        height=20,
        density=0.2,
        seed=1
    )

    visualize_comparison(warehouse)


if __name__ == "__main__":
    main()