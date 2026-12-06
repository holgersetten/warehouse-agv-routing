# Title and Authors

- **Title:** Evaluating Search Algorithms for Warehouse AGV Routing: Computational Efficiency and Path Optimality
- **Course / Topic:** AI2a --- Search
- **Team:** Holger Setten, n. 226092
- **Repository:** https://github.com/holgersetten/warehouse-agv-routing/


# Abstract

This project investigates the performance of Breadth-First Search (BFS), Greedy Best-First Search (GBFS) and A* in a simulated warehouse environment. The objective is to evaluate how obstacle density affects computational efficiency and the trade-off between search effort and path optimality.

The algorithms are evaluated on 1,500 randomly generated grid maps across three grid sizes and five obstacle densities, resulting in 45,000 algorithm executions. Performance is measured using execution time, expanded nodes, peak frontier size and path length.

GBFS achieved the lowest computational effort on average on solvable maps but frequently produced suboptimal paths. BFS and A* consistently found optimal paths, while A* expanded fewer nodes than BFS on average. Contrary to the initial hypothesis, the relative node reduction achieved by A* increased with obstacle density up to 30%.

The main limitations are the simplified warehouse representation, fixed start and goal positions, and the limited number of solvable maps at high obstacle densities.


# Introduction

Automated Guided Vehicles (AGVs) are used in warehouses to transport goods between locations. Efficient route planning is important because both computational effort and travel distance can influence operational performance. Different search algorithms may prioritise computational efficiency or solution quality. Understanding this trade-off is therefore relevant when selecting a search algorithm for warehouse routing.

## Research Questions

### RQ1: Computational efficiency

"How does obstacle density influence the computational efficiency of BFS, GBFS and A*?"

### RQ2: Efficiency-optimality trade-off

"What is the trade-off between computational efficiency and path optimality for BFS, GBFS and A* across different obstacle densities?"

## Hypothesis

### H1

"GBFS and A* are expected to expand fewer nodes than BFS on solvable maps. However, their relative advantage is expected to decrease as obstacle density increases (because Manhattan distance does not take obstacles into consideration)."

### H2

"GBFS is expected to expand fewer nodes than A*, but may produce longer paths. BFS and A* are expected to consistently find optimal paths whenever a solution exists (because GBFS prioritises estimated distance to the goal without considering accumulated cost)."

# Background

## Informed and uninformed search

Russell and Norvig [1] distinguish between uninformed and informed search in search algorithms. Uninformed search algorithms, such as BFS, explore the search space without estimating the remaining distance to the goal. Informed search algorithms, such as GBFS and A*, use heuristics to guide the search. A* was introduced by Hart, Nilsson and Raphael in 1968 [2]. The algorithm combines the cost of reaching a state with an estimate of the remaining cost to the goal.


# Problem definition

## Objective function

Rather than developing a new search algorithm, this project compares existing algorithms in a simulated warehouse environment. The main focus is how obstacle density and grid size affect comptational efficiency and path optimality. The objective is to minimise the total path cost:

$$
C(P)=\sum_{i=1}^{n}c_i=n
$$

where $n$ is the numbrer of movements in path $P$, and $C_i = 1$ is the cost of each movement.

Since each movement has a unit cost, minimising the total cost is equivalent to minimising the path length.

This objective is clear and measurable, is consistent with uniform movement cost and enables direct comparison of solution quality.

## Assumptions

**State representations**: A single AGV operates in a two-dimensional grid with static obstacles. Orientation, velocity, battery level and energy consumption are not modelled to reduce complexity.

**Action space and movement cost**: The AGV can move one cell at a time in four cardinal directions, to represent movement along warehouse ailes and avoid diagonal corner cutting. Each move costs one unit, which ensures uniform distances and costs.

**Observation space**: The environment is fully observable. The AGV has complete knowledge of the warehouse layout, including all obstacles, its current position and the goal position. This ensures a controlled comparison between search algorithms.

**Initial state and goal test**: Both the start and finish state is fixed, and both cells must remain free of obstacles. The goal is reached when the AGV occupies the exact goal cell. This ensures consistent conditions and controlled comparisons across maps, and removes start and goal placement as a variable.

## Baseline

BFS is used as the baseline for both computational efficiency and path optimality, as it guarantees an optimal path under uniform movement costs.

# Method

## Approach overview

Obstacles are randomly sampled from eligible grid cells without replacement until the specified obstacle density is reached. The initial and goal cells are excluded from sampling. Fixed random seeds ensure reproducibility.

The number of obstacles is calculated as: $n$ = $\lfloor W\cdot H\cdot d\rfloor $, where $W$ and $H$ are the grid dimensions and $d$ is
the desired obstacle density.

## Search Algorithms

This prject will compare three search algorithms; BFS, GBFS and A*. This covers informed and uninformed search, and avoids redundant algorithms under uniform movement costs.

### Breadth-First Search (BFS)

BFS uses a FIFO queue to explore states in order of increasing depth. A visited set prevents repeated state exploration, while a parent dictionary enables path reconstruction. Under uniform movement costs, BFS guarantees an optimal path and therefore serveres as our baseline.

### Greedy Best-First Search (GBFS)

GBFS uses a priority queue to select the state with the lowest estimated distance to the goal. Manhattan distance is used as the heuristic because the environment permits only cardinal movements. Unlike BFS, GBFS does not guarantee an optimal path, as accumulated path cost is not considered.

### A* Search

A* uses a priority queue ordered by the evaluation function:
$ f(n)=g(n)+h(n) $
where:
- \(g(n)\) is the accumulated path cost from the initial state to node \(n\).
- \(h(n)\) is the estimated remaining cost from node \(n\) to the goal, calculated using Manhattan distance.

Previously discovered states are updates when a lower-cost path is found. Outdated queue entries are ignored.

## Heuristic and tie-breaking

Both GBFS and A* use Manhattan distance as their heuristic function:
$
h(n)=|x_n-x_g|+|y_n-y_g|
$
where \((x_n,y_n)\) represents the current position and \((x_g,y_g)\) represents the goal position.

Manhattan distance is admissible and consistent in a four-connected grid with uniform unit movement costs, as it never overestimates the actual cost of reaching the goal.

Lexicographical tie-breaking provides a simple and deterministic way of resolving equal priorities, ensuring reproducible search behaviour. However, alternative tie-breaking strategies may influence the computational performance of the algorithms. States with equal priorities are ordered lexicographically by their coordinates.

# Experimental Setup

All experiments are conducted in a simulated warehouse environment. Each generated map is shared across all three search algorithms to ensure a fair comparison.

## Experimental parameters

The experiments use three grid sizes (20x20, 50x50, 100x100) and five obstacle densities (0%, 10%, 20%, 30%, 40%), with 100 map instances per combination. Each algorithm is executed 10 times per instance, resulting in **45000 executions**. The selected grid sizes and obstacle densities allow evalutaion of scalability and search performance under varying environmental constraints.

## Handling infeasible instances

Maps without a valid path between initial state and goal state are retained in the experiments, and their runtime and expanded nodes are recorded. Search algorithms return *NO_PATH* when the search space is exhausted without reaching the goal. This avoids selection bias towards solvable maps, allows evaluation of unsuccessful searches and enables analysis of how obstacale density affects map feasiblity.

## Evalution metrics

| Metric | Purpose | Research question |
| --- | --- | --- |
| Execution time (ms) | Measure computational efficiency | RQ1, RQ2 |
| Expanded nodes | Measure search effort | RQ1, RQ2 |
| Peak frontier size | Provide a proxy for frontier memory usage | RQ1 |
| Path length | Measure solution quality | RQ2 |
| Relative node reduction | Measure search effort reduction compared to BFS | RQ1 |
| Relative optimality gap | Measure deviation from the optimal path length | RQ2 |
| Feasibility rate | Measure the proportion of solvable instances | Supporting analysis |

**Relative optimality gap**
The relative optimality gap measures how much longer a path is compared to the optimal path found by BFS.

$$
G=\frac{L_{\text{algorithm}}-L_{\text{BFS}}}{L_{\text{BFS}}}\cdot100
$$

where $L$ is the path length and 0% indicates optimality.

**Relative node reduction**
The relative node reduction measures the reduction in expanded nodes compared to BFS.

$$
R=\frac{N_{\text{BFS}}-N_{\text{algorithm}}}{N_{\text{BFS}}}\cdot100
$$

where $N$ is the number of expanded nodes.

Both metrics are calculated per solvable map and averaged by grid size, obstacle density and algorithm.

## Experimental protocol

Execution time is measured using Python's 'perf_counter()' in milliseconds, excluding map generation, console output and visualisation. The median of 10 repetitions is recorded to reduce the influence of outliers. Algorithm execution order is randomised using a fixed seed (42) to reduce order effects and ensure reproducibility.

The full factorial design comprises 1500 map instances, 45000 algorithm executions and 4500 observations. Each observation includes map and algorithm parameters, search status, path length, expanded nodes, peak frontier size, median execution time and repetition count.

Results are exported to CSV for exploratory data analysis. A preliminary 10x10 pilot experiment was conducted to verify the implementation and metric collection.

# Results

## Data validation

All three algorithms agreed on the feasibility of every map instance. BFS and A* returned identical path lengths on all solvable maps. GBFS never returned a shorter path than BFS.

Missing values occur only in path_length, with 1407 missing values corresponding to unsuccessful searches. No observations were removed during data cleaning and no inconsistencies were identified.

## Map feasibility

Of the 1500 generated maps, 469 (31.27%) were unsolvable, and all three algorithms correctly identified these instances. [Map feasibility](img/feasibility.png) decreased substantially with increasing obstacle density: approximately 87% of maps were were solvable at 20%, 53-56% at 30% and 3-8% at 40%.

All grid sizes showed similar trends, suggesting that obstacle density had a greater influence on feasibility than grid size under the tested conditions. Results at 40% obstacle density should be interpreted catiously due to the limited number of solvable maps (8, 5 and 3 for the respective grid sizes).

## RQ1: Computational efficiency

GBFS achieved the lowest mean [execution time](img/execution_time_ms_success.png) and fewest [expanded nodes](img/expanded_nodes_success.png) across all tested configurations on solvable maps. As obstacle density increased, BFS generally expanded fewer nodes, while GBFS showed the opposite trend. A* achieved increasing relative node reduction up to 30% obstacle density.

Despite fewer node expansions, A* was slower than BFS at low obstacle densities, potentially due to priority queue operations, heuristic calculations and path-cost management. BFS generally maintaned the smallest [peak frontier size](img/peak_frontier_size_success.png).

On unsolvable maps, all algorithms expanded the same number of nodes on average, with BFS generally achieving the lowest execution time.

## Relative node reduction

GBFS showed a decreasing [relative node reduction](img/node_reduction.png) compared to BFS as obstacle density increased, while A* showed the opposite trend up to 30% across all grid sizes.

On 100x100 grids, GBFS reduced node expansions by 98.02% at 0% obstacle density, and 82.15% at 40%. For A*, the reduction increased from 0.99% at 0% to 68.81% at 30%.

## RQ2: Efficiency-optimality trade-off

BFS and A* found optimal paths on all 1031 solvable maps, whereas GBFS found optimal paths in only 32.59% of cases. The mean [optimality gap](img/optimality_gap.png) for GBFS increased with obstacle density up to 30% across all grid sizes, and the largest individual gap was 78.9%.

On 100x100 grids with 30% obstacle density, BFS and A* found equally short paths (mean length 200.47), whereas GBFS found longer paths (254.36) while expanding far fewer nodes (385 vs 6836 for BFS and 2131 for A*) and achieving the lowest execution time (0.662 ms vs 7.622 for BFS and 4.151 for A*).

Overall, A* maintained optimality while reducing search effort relative to BFS, whereas GBFS achieved greater reductions in search effort at the cost of longer paths. See [trade-off](img/tradeoff.png).

## Qualitative visualisation

A 20x20 map with 20% obstacle density (seed 1) was selected as a representative example, as its GBFS optimality gap (15.79%) is close to the group mean (15.09%) [search comparison](img/search_comparison.png).

BFS extended 303 nodes, compared to 184 for A* and 50 for GBFS. BFS and A* found paths of 38 steps, whereas GBFS found a longer path of 44 steps.

This is a selected example and should not be generalised to all warehouse layouts.

# Discussion

## Interpretation of RQ1

The unexpected improvement of A* relative to BFS may be explained by the distribution of f-values. On an empty grid, with start and goal at opposite corners, all nodes reached through their shortest path have identical f-values, making search behaviour dependent on lexicographical tie-breaking. Introducing obstacles can create differences in f-values, potentially improving search guidance.

In contrast, GBFS relies solely on Manhattan distance, which ignores obstacles. Increasing obstacle density may therefore force GBFS to explore additional nodes, reducing its relative advantage.

On unsolvable maps, heuristic guidance provides no reduction in searh effort because the entire reachable area must be explored. BFS generally performs faster due to its lower computational overhead. 

H1 is therefore partially supported. However, alternative heuristics, tie-breaking strategies and start and goal positions could influence these findings.

## Interpretation of RQ2 

GBFS prioritises estimated distance to the goal without considering accumulated path cost, explaining its low search effort but potentially subpotimal paths. A* considers both costs, maintaining path optimality while reducing node expansions relative to BFS on average.

In real warehouses, the reduced planning time of GBFS may be outweighed by increased travel distance, travel time and energy consumption, although the latter two were not measured in this experiment.

Overall, the results support H2.

## Limitations

The simplified warehouse model assumes random static obstacles, fixed start and goal positions, full observability and uniform movement costs, limiting its applicability to real warehouses.

Only one heuristic and tie-breaking strategy were evaluated. Few solvable maps at 40% obstacle density limit the reliability of comparisons. Execution time and peak frontier size are implementation-dependent and do not directly represent physical travel time or total memory consumption.


# Conclusion

## Answer to RQ1

GBFS achieved the lowest execution time and fewest node expansions on average across all solvable configurations, but its relative advantage decreased with obstacle density. A* shoed the opposite trend up to 30%. On unsolvable maps, BFS was generally fastest. These findings partially support H1.

## Answer to RQ2

BFS and A* constantly found optimal paths, while GBFS achieved greater computational efficiency at the expense of path optimality. These findings support H2.

## Key takeaway

Under the tested conditions, A* provides a suitable balance between computational efficiency and path optimality. GBFS is preferable when planning speed is prioritised over path optimality, while BFS remains a reliable baseline.

# References

[1] Russell, S. J., & Norvig, P. Artificial Intelligence: A Modern Approach. 4th edition, Pearson, Chapter 3: Solving Problems by Searching.

[2] Hart, P. E., Nilsson, N. J., & Raphael, B. (1968). A Formal Basis for the Heuristic Determination of Minimum Cost Paths. IEEE Transactions on Systems Science and Cybernetics, 4(2), 100–107. https://doi.org/10.1109/TSSC.1968.300136

## Reproducibility Checklist

TODO

- [ ] Public repository link included
- [ ] README includes setup (e.g. dependencies) + run instructions
- [ ] Each member has non-trivial commits
- [ ] Presentation slides