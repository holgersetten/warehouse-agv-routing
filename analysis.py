import pandas as pd
import matplotlib.pyplot as plt

from config import (
    GRID_SIZES, 
    DENSITIES,
    RESULTS_PATH, 
    IMG_DIR
)

MAP_KEYS = ["width", "height", "density", "seed"]

METRICS = {
    "execution_time_ms": "Execution time (ms)",
    "expanded_nodes": "Expanded nodes",
    "peak_frontier_size": "Peak frontier size"
}

# HELPER METHODS

def load_data():
    return pd.read_csv(RESULTS_PATH)

def configure_axis(ax, title, ylabel):
    ax.set_title(title)
    ax.set_xlabel("Obstacle density")
    ax.set_ylabel(ylabel)
    ax.set_xticks(DENSITIES)
    ax.set_xticklabels([f"{d:.0%}" for d in DENSITIES])
    ax.grid(alpha=0.3)

def save_figure(fig, filename):
    IMG_DIR.mkdir(parents=True, exist_ok=True)
    fig.tight_layout()
    fig.savefig(IMG_DIR / filename, dpi=300)
    plt.show()
    plt.close(fig)

def create_subplots():
    fig, axes = plt.subplots(
        1, len(GRID_SIZES), 
        figsize=(5 * len(GRID_SIZES), 5),
        squeeze=False,
        sharey=True
    )
    return fig, axes[0]

def calculate_node_reduction(nodes):
    return (1 - nodes.div(nodes["BFS"], axis=0)) * 100

def calculate_optimality_gap(paths):
    return (paths.div(paths["BFS"], axis=0) - 1) * 100


# ANALYSIS METHODS

def validate_data(df):
    print("\n--- DATA VALIDATION ---")

    print("Observations:", len(df))
    print("Duplicates:", df.duplicated(
        subset=MAP_KEYS + ["algorithm"]
    ).sum())

    print("\nMissing values:")
    print(df.isna().sum())

    print("\nSearch status:")
    print(df["status"].value_counts())


def validate_algorithms(df):
    print("\n--- ALGORITHM CONSISTENCY ---")

    status = df.pivot(
        index=MAP_KEYS,
        columns="algorithm",
        values="status"
    )

    status_mismatches = (
        status.nunique(axis=1) != 1
    ).sum()

    paths = df.pivot(
        index=MAP_KEYS,
        columns="algorithm",
        values="path_length"
    )

    solvable = paths[status["BFS"] == "SUCCESS"]

    optimality_mismatches = (
        solvable["BFS"] != solvable["A*"]
    ).sum()

    gbfs_shorter = (
        solvable["GBFS"] < solvable["BFS"]
    ).sum()

    print("Status mismatches:", status_mismatches)
    print("BFS/A* length mismatches:", optimality_mismatches)
    print("GBFS shorter than BFS:", gbfs_shorter)


def analyse_feasibility(df):
    print("\n--- FEASIBILITY ANALYSIS ---")

    maps = df[df["algorithm"] == "BFS"].copy() # keep one observation per map and create a independent copy

    maps["solvable"] = maps["status"] == "SUCCESS"

    feasibility = maps.groupby(
        ["width", "density"]
    )["solvable"].mean() * 100  # mean() calculates solvable maps

    table = feasibility.unstack(level="width")

    print(table)

    ax = table.plot(marker="o")

    configure_axis(
        ax,
        "Map feasibility by obstacle density",
        "Solvable maps (%)"
    )

    ax.set_ylim(0, 105)
    ax.legend(title="Grid size")

    save_figure(ax.figure, "feasibility.png")


def analyse_efficiency(df):
    print("\n--- RQ1: COMPUTATIONAL EFFICIENCY ---")


    for status in ["SUCCESS", "NO_PATH"]:
        subset = df[df["status"] == status]

        summary = subset.groupby(
            ["width", "density", "algorithm"]
        )[list(METRICS.keys())].mean()

        print(f"\n{status}:")
        print(summary.round(3))

        for metric, label in METRICS.items():
            fig, axes = create_subplots()

            for ax, size in zip(axes, GRID_SIZES):
                size_data = subset[
                    subset["width"] == size
                ]

                table = size_data.groupby(
                    ["density", "algorithm"]
                )[metric].mean().unstack()

                if table.empty:
                    ax.set_title(f"{size}x{size}: No data")
                    continue

                table.plot(ax=ax, marker="o")

                configure_axis(ax, f"{size}x{size}", label)

            fig.suptitle(f"{label} - {status}")

            save_figure(fig, f"{metric}_{status.lower()}.png")


def analyse_node_reduction(df):
    print("\n--- RELATIVE NODE REDUCTION ---")

    solvable = df[df["status"] == "SUCCESS"]

    nodes = solvable.pivot(
        index=MAP_KEYS,
        columns="algorithm",
        values="expanded_nodes"
    )

    reduction = calculate_node_reduction(nodes).drop(columns="BFS")

    summary = reduction.groupby(
        ["width", "density"]
    ).mean()

    print(summary.round(2))

    fig, axes = create_subplots()

    for ax, size in zip(axes, GRID_SIZES):
        summary.loc[size].plot(ax=ax, marker="o")

        configure_axis(ax, f"{size}x{size}", "Node reduction (%)")
        ax.axhline(0, color="grey", linestyle="--")

    fig.suptitle("Expanded node reduction relative to BFS")
    save_figure(fig, "node_reduction.png")


def analyse_variability(df):
    print("\n--- COMPUTATIONAL VARIABILITY ---")

    summary = df.groupby(
        ["status", "width", "density", "algorithm"]
    )[list(METRICS)].agg(["mean", "std"])

    print(summary.round(3))

    summary.to_csv(RESULTS_PATH.parent / "efficiency_summary.csv")


def analyse_optimality(df):
    print("\n--- RQ2: PATH OPTIMALITY ---")

    solvable = df[df["status"] == "SUCCESS"]

    paths = solvable.pivot(
        index=MAP_KEYS,
        columns="algorithm",
        values="path_length"
    )

    # calculates percentage deviation from the optimal length
    # (BFS) for each map
    gaps = calculate_optimality_gap(paths)

    summary = gaps.groupby(
        ["width", "density"]
    ).mean()

    print("\nMean path length:")
    print(paths.groupby(["width", "density"]).mean().round(2))

    print("\nMean optimality gap (%):")
    print(summary.round(2))

    print("\nMaximum optimality gap (%):")
    print(gaps.max().round(2))

    print("\nOptimal solutions (%):")
    print((gaps == 0).mean().mul(100).round(2))

    fig, axes = create_subplots()

    for ax, size in zip(axes, GRID_SIZES):
        summary.loc[size].plot(ax=ax, marker="o")

        configure_axis(
            ax,
            f"{size}x{size}",
            "Optimality gap (%)"
        )

    fig.suptitle("Relative optimality gap")
    save_figure(fig, "optimality_gap.png")

def analyse_tradeoff(df):
    solvable = df[df["status"] == "SUCCESS"]

    nodes = solvable.pivot(
        index=MAP_KEYS,
        columns="algorithm",
        values="expanded_nodes"
    )

    paths = solvable.pivot(
        index=MAP_KEYS,
        columns="algorithm",
        values="path_length"
    )

    reduction = calculate_node_reduction(nodes)
    gaps = calculate_optimality_gap(paths)

    mean_reduction = reduction.groupby(["width", "density"]).mean()
    mean_gaps = gaps.groupby(["width", "density"]).mean()

    fig, axes = create_subplots()

    for ax, size in zip(axes, GRID_SIZES):
        for algorithm in mean_gaps.columns:
            x = mean_reduction.loc[size, algorithm]
            y = mean_gaps.loc[size, algorithm]

            ax.scatter(x, y, label=algorithm)

            if algorithm != "BFS":
                for density in x.index:
                    ax.annotate(
                        f"{density:.0%}",
                        (x.loc[density], y.loc[density]),
                        xytext=(4, 5),
                        textcoords="offset points"
                    )

        ax.set_title(f"{size}x{size}")
        ax.set_xlabel("Node reduction (%)")
        ax.set_ylabel("Optimality gap (%)")
        ax.set_xlim(-5, 110)
        ax.set_ylim(-2, 35)
        ax.grid(alpha=0.3)
        ax.legend()

    fig.suptitle("Efficiency-optimality trade-off")
    save_figure(fig, "tradeoff.png")


# TEMP

def find_example(df):
    paths = df[df["status"] == "SUCCESS"].pivot(
        index=MAP_KEYS,
        columns="algorithm",
        values="path_length"
    )

    examples = paths[
        (paths.index.get_level_values("width") == 20) &
        (paths.index.get_level_values("density") == 0.2) &
        (paths["GBFS"] > paths["BFS"])
    ]

    print(examples.head(10))


if __name__ == "__main__":
    df = load_data()
    find_example(df)
    validate_data(df)
    validate_algorithms(df)
    analyse_feasibility(df)
    analyse_efficiency(df)
    analyse_node_reduction(df)
    analyse_variability(df)
    analyse_optimality(df)
    analyse_tradeoff(df)