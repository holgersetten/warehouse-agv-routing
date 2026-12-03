import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path

IMG_DIR = Path(__file__).resolve().parent / "docs" / "img"
IMG_DIR.mkdir(parents=True, exist_ok=True)

MAP_KEYS = ["width", "height", "density", "seed"]

def load_data():
    return pd.read_csv("results.csv")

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

if __name__ == "__main__":
    df = load_data()
    validate_data(df)
    validate_algorithms(df)
    analyse_feasibility(df)