<<<<<<< 4/data-analysis
# Warehouse AGV Routing

A comparative study of BFS, GBFS and A* for warehouse AGV
routing, investigating computational efficiency and path
optimality across different grid sizes and obstacle densities.

## Requirements

- Python 3.x
- Pandas
- Matplotlib

## Installation

```bash
git clone https://github.com/holgersetten/warehouse-agv-routing.git
cd warehouse-agv-routing
pip install -r requirements.txt
```

## Running experiments

From the repository root, run:

```bash
python experiments.py
```

The experiment runner writes measurements to `results/results.csv`.

## Generating results

After running the experiments, run:

```bash
python analysis.py
```

The analysis script reads `results/results.csv`, writes a summary to
`results/efficiency_summary.csv`, and saves the plots in `docs/img/`.

## Experimental configuration

- Grid sizes: 20×20, 50×50 and 100×100
- Obstacle densities: 0%, 10%, 20%, 30% and 40%
- 100 map instances per combination
- 10 repetitions per algorithm
- 45,000 algorithm executions
- Fixed random seeds for reproducibility

## Report and slides

[Report (PDF)](docs/report.pdf)
[Slides (PDF)](docs/slides.pdf)

## Author

Holger Setten — 226092

Artificial Intelligence and Data Science, UNIMORE
=======

>>>>>>> main
