import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path

IMG_DIR = Path(__file__).resolve().parent / "docs" / "img"
IMG_DIR.mkdir(parents=True, exist_ok=True)

MAP_KEYS = ["width", "height", "density", "seed"]

def load_data():
    return pd.read_csv("results/results.csv")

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

    ax.set_title("Map feasibility by obstacle density")
    ax.set_xlabel("Obstacle density")
    ax.set_xticks([0, 0.1, 0.2, 0.3, 0.4])
    ax.set_xticklabels(["0%", "10%", "20%", "30%", "40%"])
    ax.set_ylabel("Solvable maps (%)")
    ax.set_ylim(0, 105)

    ax.legend(title="Grid size")
    ax.grid(alpha=0.3)

    plt.tight_layout()
    plt.savefig(IMG_DIR / "feasibility.png", dpi=300)
    plt.show()

def analyse_efficiency(df):
    print("\n--- RQ1: COMPUTATIONAL EFFICIENCY ---")

    metrics = {
        "execution_time_ms" : "Execution time (ms)",
        "expanded_nodes" : "Expanded nodes",
        "peak_frontier_size" : "Peak frontier size"
    }

    for status in ["SUCCESS", "NO_PATH"]:
        subset = df[df["status"] == status]

        summary = subset.groupby(
            ["width", "density", "algorithm"]
        )[list(metrics.keys())].mean()

        print(f"\n{status}:")
        print(summary.round(3))

        for metric, label in metrics.items():
            fig, axes = plt.subplots(
                1, 3, figsize=(15, 5)
            )

            for ax, size in zip(axes, [20, 50, 100]):
                size_data = subset[
                    subset["width"] == size
                ]

                table = size_data.groupby(
                    ["density", "algorithm"]
                )[metric].mean().unstack()

                if table.empty:
                    ax.set_title(f"{size}x{size}: No data")
                    continue

                table.plot(
                    ax=ax,
                    marker="o"
                )

                ax.set_title(f"{size}x{size}")
                ax.set_xlabel("Obstacle density")
                ax.set_ylabel(label)
                ax.set_xticks([0, 0.1, 0.2, 0.3, 0.4])
                ax.set_xticklabels(["0%", "10%", "20%", "30%", "40%"])
                ax.grid(alpha=0.3)

            fig.suptitle(f"{label} - {status}")

            plt.tight_layout()
            plt.savefig(
                IMG_DIR / f"{metric}_{status.lower()}.png",
                dpi=300
            )
            plt.show()
            plt.close(fig)

if __name__ == "__main__":
    df = load_data()
    validate_data(df)
    validate_algorithms(df)
    analyse_feasibility(df)
    analyse_efficiency(df)