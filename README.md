# Warehouse AGV Routing

A comparative study of search algorithms for Automated Guided
Vehicle (AGV) routing in simulated warehouse environments.

Developed as part of the Artificial Intelligence and Data
Science course at the University of Modena and Reggio Emilia.

## Project overview

The project investigates the performance of three search algorithms:

- Breadth-First Search (BFS)
- Greedy Best-First Search (GBFS)
- A* Search

The objective is to find the shortest valid path between a
fixed starting position and a delivery point while avoiding
obstacles.

## Model 1: Random obstacles

The warehouse is represented as a two-dimensional grid with:

- Randomly distributed static obstacles
- A single AGV
- Four-directional movement
- Uniform movement costs
- Full observability
- Deterministic state transitions

## Model 2

Not born yet.

## Research questions

- **RQ1:** How does obstacle density influence the computational
  efficiency of BFS, GBFS and A*?
- **RQ2:** What is the trade-off between computational efficiency
  and path optimality across different obstacle densities?

## Installation

Clone the repository:

    git clone https://github.com/holgersetten/warehouse-agv-routing.git
    cd warehouse-agv-routing

Install dependencies:

    python -m pip install -r requirements.txt

## Documentation

The project report, including design decisions, experimental
methodology, results and discussion, is available in
[docs/report.md](docs/project-log.md).
