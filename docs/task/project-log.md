# Project Report Template (4–8 pages)

> Replace bracketed placeholders like [TODO: ...].
> Keep the report concise and focused on one clear
> research question.

## Title and Authors

- **Title:** [TODO: Short descriptive title]
- **Course / Topic:** [TODO: e.g., AI2a --- Search]
- **Team:** Holger Setten, n. 226092
- **Repository:** https://github.com/holgersetten/warehouse-agv-routing/

## Abstract (≈ 150–250 words)

- **Problem:** [TODO]
- **Method:** [TODO]
- **Key results:** [TODO]
- **Main limitations:** [TODO]

## 1. Introduction

- **Research question(s) (RQ1, RQ2, ...):** [TODO]
- **Contributions (bullet list):** [TODO]

### RQ1: Computational efficiency

**RQ1**:
>"How does obstacle density influence the computational efficiency of BFS, GBFS and A*?"

**Metrics**:
- Execution time
- Expanded nodes
- Peak frontier size (proxy for memory usage)

**H1**: GBFS and A* are expected to expand fewer nodes than BFS on solvable maps. However, their relative advantage is expected to decrease as obstacle density increases (because Manhattan distance does not take obstacles into consideration).

### RQ2: Efficiency-optimality trafe-off

**RQ2**:

>"What is the trade-off between computational efficiency and path optimality for BFS, GBFS and A* across different obstacle densities?"

**Metrics**:
- Path length
- Relative optimality gap (percentage deviation from the optimal path)
- Expanded nodes

**H2**: GBFS is expected to expand fewer nodes than A*, but may produce longer paths. BFS and A* are expected to consistently find optimal paths whenever a solution exists (because GBFS prioritises estimated distance to the goal without considering accumulated cost).

## 2. Related Work / Background

- Summarize key references needed to understand the problem.
- Explain if and how your work differs (problem setting,
  method, evaluation, constraints, etc.).

Search algorithms are a fundamental part of artificial intelligence and can be used to solve pathfinding problems.

Russel and Norvig [1] distinguish between uninformed and informed search. Uninformed search algorithms, such as BFS, explore the search space without estimating the remaining distance to the goal. Informed search algorithms, such as GBFS and A*, use heuristics to guide the search.

A* was introduced by Hart, Nilsson and Raphael in 1968 [2]. The algorithm combines the cost of reaching a state with an estimate of the remaining cost to the goal.

Rather than developing a new search algorithm, this project compares existing algorithms in a simulated warehouse environment. The main focus is how obstacle density and grid size affect comptational efficiency and path optimality.

## 3. Problem Definition

Clearly define the computational problem you are solving.

- **Assumptions:** [TODO]
- **Objective / cost function:** [TODO]
- **Baselines (if any):** [TODO]

If applicable, provide a formalization (e.g., state space,
action set, transition model, reward/cost, termination
condition).

### Assumptions

- A single AGV operates in a two-dimensional grid.
- Obstacles are static
- The environment is fully observable
- Movement is deterministic
- Each valid movement has a cost of 1

### Problem formalisation

| Component | Definition |
| ---: | ---: |
| State space | All unoccupied grid cells (x, y) |
| Initial state | (0, H - 1) |
| Goal state | (W - 1, 0) |
| Actions | North, South, East and West |
| Transition model | Move one cell in the selected direction |
| Constraints | No movement through obstacles or outside grid boundaries |
| Movement cost | 1 per valid movement |
| Termination | Goal reached or frontier exhausted |

W and H represent the width and height of the warehouse.

### Objective function

The objective is to minimise the total path cost:

$$
C(P)=\sum_{i=1}^{n}c_i=n
$$

Since each movement has a unit cost, minimising the total cost is equivalent to minimising the path length.

### Baseline

BFS is used as the baseline for both computational efficiency and path optimality, as it guarantees an optimal path under uniform movement costs.

## 4. Method

Describe what you implemented and why.

- **Approach overview:** [TODO]
- **Algorithms / models:** [TODO]
- **Key design choices (and **Rationale**):** [TODO]
- **Hyperparameters / settings:** [TODO]


### Breadth-First Search (BFS)

BFS uses a FIFO queue to explore states in order of increasing depth. A visited set prevents repeated state exploration, while a parent dictionary enables path reconstruction.

Under uniform movement costs, BFS guarantees an optimal path and therefore serveres as our baseline.

### Greedy Best-First Search (GBFS)

GBFS uses a priority queue to select the state with the lowest estimated distance to the goal.

Manhattan distance is used as the heuristic because the environment permits only cardinal movements.

Unlike BFS, GBFS does not guarantee an optimal path, as accumulated path cost is not considered.

States with equal heuristics values are ordered lexicographically by their coordinates.

### A* Search

A* uses a priority queue ordered by the evaluation function f(n) = g(n) + h(n), where g(n) is the accumulated path cost and h(n) is the Manhattan distance to the goal.

Previously discovered states are updates when a lower-cost path is found. Outdated queue entries are ignored.

Manhattan distance is admissible and consistent under four-directional movement with unit costs. Therefore, A* guarantees an optimal path in our environment.

States with equal priorities are ordered lexicographically by their coordinates.

### Status Model 1

| Design choice | Selected approach |
|------------|------------|
| Warehouse layout| Random obstacles|
| State space| Coordinates (x, y)|
| # robots| 1|
| Action space| Four directions|
| Movement cost| 1 per valid movement |
| Observation space| Full observability|
| Initial state| Down-left corner|
| Goal state| Right-up corner|
| Transition model| Deterministic |
| Objective function| Shortest path|
| Infeasible instances| Retained|
| Search algorithms | BFS, GBFS and A*|

### Decision  01: Warehouse layout

I will initially implement a grid environment with randomly distributed obstacles.

**Rationale**:
- Lower initial implementation complexity.
- Direct control over density.
- Easier testing and verification of search algorithms.
- Reproducible experimental conditions.

The environment will be designed independently of the map generation method, allowing structured warehouse layouts to be introduced later.

Structured layouts are a planned extension, not part of the initial implementation.

### Decision  02: State representation and movement cost

The state of the AGV is represented as a coordinate pair (x, y) in a two-dimensional grid.

Assumption:
- A single AGV operates in the environment.
- Obstacles are static.
- Each valid movement has a unit cost of 1.
- Orientation, velocity, battery level and energy consumption are not explicitly modelled.

**Rationale**:
- Reduces the complexity of the state space.
- Allows a controlled comparison of search algorithms.
- Establishes a simple baseline for future extensions.

### Decision  03: Action space

The AGV operates in a 4-connected grid, allowing movement in four cardinal directions:
North, South, East and West.

Each valid movement has a unit cost of 1.

**Rationale**:
- Represents movement along warehouse aisles.
- Ensures uniform movement distances and costs.
- Avoids diagonal corner-cutting.
- Allows the use of Manhattan distance as an admissible and consistent heuristic for A*.

Diagonal movements are excluded from the initial model.

### Decision 04: Observation space

The environment is fully observable. The AGV has complete knowledge of the warehouse layout, including all obstacles, its current position and the goal position.

Route planning is performed before movement begins.

**Rationale**:
- Enables a controlled comparison of search algorithms.
- Eliminates uncertainty cause by limited sensing.
- Avoids the additional complexity of online replanning.

Partial observability is a potential future extension.

### Decision 05: Initial state and goal test
Both states is fixed:
- Initial state: (0, H-1)
- Goal state: (W-1, 0)

W and H represent the width and height of the warehouse.

Both cells must remain free of obstacles.

The goal is reached when the AGV occupies the exact goal cell.

**Rationale**:
- Ensures consistent experimental conditions.
- Enables controlled comparisons across maps.
- Removes start and goal placement as an additional experimental variable.

### Decision 06: Transition model

The environment is deterministic. Every valid action moves the AGV exactly one cell in the chosen cardinal direction.

Constraints:
- The AGV cannot move outside the grid boundaries.
- The AGV cannot enter cells occupied by obstacles.
- Obstacles occupy entire grid cells.
- Invalid actions are excluded from the search.

**Rationale**:
- Ensures predictable state transitions
- Simplifies verification of search algorithms.
- Isolates algorithm performance from physical uncertainty.

Stochastic movements are excluded from the initial model.

### Decision 07: Objective function

The objective is to minimise the total path cost from the initial state to the goal state:

$$
C(P)=\sum_{i=1}^{n}c_i=n,
$$

where n is the number of movements.

Since, in the initial model, every valid movement has a unit cost of 1, minimising path cost is equivalent to minimising the number of movements.

**Rationale**:
- Provides a clear and measureable objective.
- Enables direct comparison of solution quality.
- Is consistent with the uniform movement cost.

Travel time, energy consumption and collision risk are not explicitly optipmised in the intial model.

### Decision 08: Infeasible instances

Maps without a valid path between initial state and goal state are retained in the experiments.

Search algorithms return NO_PATH when the search space is exhausted without reaching the goal.

If a time limit is introduced, TIMEOUT is reported separately from NO_PATH.

Runtime and expanded nodes are recorded for both solvable and unsolvable instances.

**Rationale**:
- Avoids selection bias towards solvable maps.
- Allows evaluation of unsuccessful searches.
- Enables analysis of how obstacle density affects map feasibility.

### Decision 09: Search algorithms

The initial model will compare three search algorithms:
- Breadth-First Search (BFS)
- Greedy Best-First Search (GBFS)
- A* Search

BFS serves as an uninformed, optimal baseline.

GBFS prioritises states based on their estimated distance to the goal, without guarenteeing optimality.

A* combines accumulated path cost with estimated remaining cost to find an optimal path.

Both GBFS and A* use Manhattan distance as their heuristic function.

**Rationale**:
- Compare informed and uninformed search.
- Investigate computational efficiency.
- Investigate the trade-off between search efficiency and solution quality.
- Avoid redundant algorithms such as UCS under uniform movement costs.


## 5. Experimental Setup

Explain how you test your method.

- **Data / simulation environment:** [TODO]
- **Train/validation/test split (if relevant):** [TODO]
- **Metrics (and why they answer the research question):** [TODO]
- **Protocol (number of runs, time limits, stopping criteria):** [TODO]
- **Hardware / runtime environment (optional but useful):** [TODO]

### Decision 10: Experimental parameters
| Parameter | Value |
| --- | --- |
| Grid sizes (20x20, 50x50, 100x100) | 3 |
| Obstacle densities (0%, 10%, 20%, 30%, 40%) | 5 |
| Map instaces per combination | 100 |
| Search algorithms (BFS, GBFS, A*) | 3 |
| Repetitions | 10 |
| **Total algorithm executions** | **45000** |

**Rationale**:
- Multiple grid sizes allow investigation of scalability
- Varying obstacle density directly addresses RQ1 and RQ2
- Repeated experiments reduce the influence of individual random map configurations.
- Maps without obstacles serve as a control condition.
- High obstacle densities allow investigation of infeasible instances.

All algorithms are evaluated on identical map instances to ensure a fair comparison.

The parameters will be evaluated through pilot experiments before the final experimental runs.

### Decision 11: Map generation

Obstacles are randomly sampled from eligible grid cells without replacement until the specified obstacle is reached.

The initial and goal cells are excluded from sampling.

Fixed random seeds ensure reproducibility.

All three algorithms are evaluatd on identical maps. Infeasible maps are retained.

### Evaluation metrics

#### Relative node reduction

Relative node reduction measures how many fewer nodes an algorithm expands compared to BFS.

$$
R=\left(1-\frac{N_{\text{algorithm}}}{N_{\text{BFS}}}\right)\cdot100
$$

where $N$ is the number of expanded nodes.

A positive value indicates fewer expanded nodes than BFS, while a negative value indicated more expanded nodes. A higher reduction indicates less search work.

#### Relative optimality gap

The relative optimality gap measures how much longer a path is compared to the optimal path found by BFS.

$$
G=\frac{L_{\text{algorithm}}-L_{\text{BFS}}}{L_{\text{BFS}}}\cdot100
$$

where $L$ is the path length.

A gap of 0% indicates an optimal path, while a gap of 20% indicates that the path is 20% longer than the optimal path.

Both metrics are calculated for each solvable map individually before calculating the mean for each combination of grid size, obstacle density and algorithm.

### Runtime measurement

Execution time is measured using Python's perf_counter() and reported in milliseconds.

Only the execution of the search algorithm is timed. Map generation, console output and visualisation are excluded from the measurement.

Each algorithm is executed 10 times per map instance. The median execution time is recorded to reduce the influence of outliers.

The execution order of the algorithms is randomised for each repetition using a fixed seed (42) to reduce potential order effects and ensure reprouducibility.

### Experimental protocol

A full factorial experimental design is used, combining three grid sizes, five obstacle densities and 100 random seeds.

All three search algorithms are evaluated on each map instance, with 10 repitions per algorithm.

This results in:
- 1500 map instances
- 45000 algorithm executions
- 4500 observations in the final dataset

Each observation records:
- Algorithm and map parameters
- Search status
- Path length
- Expanded nodes
- Peak frontier size
- Median execution time in milliseconds
- Number of repetitions

Results are exported to CSV for exploratory data analysis.

Infeasible instances are retained, with missing path
lengths rather than zero-length paths.

## 6. Results

Present results with figures and/or tables.

- **Main results:** [TODO]
- **Ablations / comparisons** (ablation=remove a component
  of the system to check its impact): [TODO]
- **Failure cases:** [TODO]

Include at least one plot/table that directly addresses
each research question.

### Data validation

The dataset contains 4500 observations, representing 45000 algortihm executions across 1500 map instances.

No duplicate observations were identified.

Missing values occur only in path_length, with 1407 missing values corresponding to unsuccessful searches.

No observations were removed during data cleaning.

All three algorithms agreed on the feasibility of every map instance. BFS and A* returned identical path lengths on all solvable maps. GBFS never returned a shorter path than BFS.

No inconsistencies were identified.

### Initial pilot experiment

Grid size: 10x10
Obstacle density: 20% (0.2)
Random seed: 42

| Metric | BFS | GBFS | A* |
| --- | ---: | ---: | ---: |
| Path length | 18 | 18 | 18 |
| Expanded nodes | 73 | 23 | 54 |
| Peak frontier size | 8 | 16 | 16 |

All three algorithms found an optimal path.

GBFS expanded 68,5% fewer nodes than BFS, while A* expanded 26.0% fewer nodes.

However, both informed search algorithms had a larger peak frontier size than BFS.

These preliminary results are based on a single map instance and cannot be generalised.

### Map feasibility

![Map_feasibility](img/feasibility.png)
*Figure: Percentage of solvable maps based on 100 map instances per grid size and obstacle density*

Map feasibility decreases substantially as obstacle density increases. At 20% obstacle density, around 87% of maps remain solvable, compared to 53-56% at 30% and only 3-8% at 40%.

All three grid sizes show similar trends, suggesting that obstacle densit has a greater influence on feasibility than grid size in our experiments.

At 40% obstacle density, only 8, 5 and 3 out of 100 maps were solvable for the 20x20, 50x50 and 100x100 gris, respectively. The average performance metrics for successfull searches at this density are therefore based on very few maps and should be interpreted with caution.

### RQ1: Computational efficiency

GBFS achieved the lowest mean execution time and expanded the fewest nodes across all tested combinations of grid size and obstacle density on solvable maps.

BFS generally expanded fewer nodes as obstacle density increased, while GBFS exhibited the opposite overall trend. A* became increasingly efficient relative to BFS up to 30% obstacle density.

Despite expanding fewer nodes than BFS, A* exhibited higher execution times at low obstacle densities. This may be attributed to the computational overhead of priority queue operations, heuristic calculations and path-cost management.

BFS generally maintained the smallest peak frontier size, demonstrating that a reduction in expanded nodes does not necessarily translate into a smaller frontier.

On unsolvable maps, all three algorithms recorded identical mean numbers of expanded nodes within each experimental group. BFS generally achieved the lowest execution time in these cases.

Overall, the results partially support H1. Both informed search algorithms expanded fewer nodes than BFS on average on solvable maps. However, the expected reduction in relative advantage with increasing obstacle density was not consistently observed for A*.

Reminder that results at 40% obstacle density should be interpreted cautiously due to the limited number of solvable instances.

![Expanded nodes](img/expanded_nodes_success.png)
*Figure: Mean number of expanded nodes on solvable maps across grid sizes and obstacle densities.*

![Execution time](img/execution_time_ms_success.png)
*Figure: Mean execution time in milliseconds on solvable maps across grid sizes and obstacle densities.*

![Peak frontier size](img/peak_frontier_size_success.png)
*Figure: Mean peak frontier size on solvable maps across grid sizes and obstacle densities.*

### Relative node reduction

GBFS consistently exhibited a decreasing relative advantage over BFS as obstacle density increased.

In contrast, A* exhibited an increasing relative advantage up to 30% obstacle density across all three grid sizes.

On 100x100 grids, GBFS reduces node expansions by 98.02% at 0% obstacle density and 82.15% at 40%. For A*, the reduction increased from 0.99% at 0% to 68.81% at 30%.

These findings partially support H1, but contradict the predicted trend for A*.

The results at 40% obstacle density should be interpreted cautiously due to small number of solvable instances.

![Relative node reduction](img/node_reduction.png)
*Figure: Mean percentage reduction in expanded nodes relative to BFS on solvable maps.*

### RQ2: Efficiency-optimality trade-off

BFS and A* found optimal paths on all 1031 solvable map instances, while GBFS found optimal paths in 32.59% of these instances.

The mean optimality gap for GBFS increased with obstacle denstiy up to 30% across all three grid sizes. The largest individual optimality gap was 78.95%.

![Relative optimality gap](img/optimality_gap.png)
*Figure: Mean percentage deviation from the optimal path length on solvable maps*

On 100x100 grids with 30% obstacle denstiy, the following results were observerd:

| Metric | BFS | A* | GBFS |
| ---: | ---: | ---: | ---: |
| Mean expanded nodes | 6836 | 2131 | 385 |
| Mean execution time (ms) | 7.622 | 4.151 | 0.662 |
| Mean path length | 200.47 | 200.47 | 254.36 |
| Mean optimality gap | 0% | 0% | 26.86% |

GBFS expanded 94.37% fewer nodes than BFS but produced paths that were on average 26.86% longer than the optimal paths.

![Trade-off](img/tradeoff.png)
*Figure: Mean relative node reduction versus mean optimality gap on solvable maps. Each labelled point represents an obstacle density*

A* maintained an optimality gap of 0% while reducting the number of expanded nodes compared to BFS. GBFS achieved greated node reductions but generally produced longer paths when obstacles were present.

### Qualitative visualisation

A 20x20 grid with 20% obstacle density and seed 1 was selected because its GBFS optimality gap (15.79%) is close to the group mean (15.09%), making it a reasonably representative example in terms of path optimality.

[Search comparison](img/search_comparison.png)
*Figure: Comparison of search behaviour on the same warehouse map. Black cells represent obstacles, light blue cells represent expanded nodes, and the blue line represents the final path.*

BFS expanded 303 nodes, while GBFS and A* expanedd 50 and 184, respectively. BFS and A* found a path of 38 steps, while GBFS found a path of 44 steps.

## 7. Discussion

Interpret the results.

- What do the results mean for the research question(s)?
- What behaviors surprised you?

### Interpretation of RQ1 Computational Efficiency

One surprising result was that A* expanded increasingly fewer nodes relative to BFS as obstacle density increased up to 30%.

On an empty grid, all nodes have the same f-value when reached through their shortest path. A* therefore has difficulties choosing which nodes to explore first. When two nodes have the same priority, the implementation chooses based on their coordinates.

When obstacles are introduced, some nodes require longer paths to reach. This can create different f-values and help A* prioritise between nodes. This could explain (have not tested other tie breaking strategies) why A* performed better relative to BFS at higher obstacale densities.

As obstacle density increases GBFS cannot move towards the goal as directly. Since Manhattan distance does not consider obstacles, GBFS may have to explore additional nodes to find a valid path. This could explain its decreasing advantage over BFS.

On unsolvable maps, all three algorithms must explore the entire reachable area before determining that no path exists. Therefore, the heuristic does not reduce the number of expanded nodes. BFS is generally faster in these cases because if performs less work per node.

It is important to note that different start and goal positions, heuristics and tie-breaking strategies could lead to different results.

The results partly support H1. 

### Interpretation of RQ2 Efficiency-Optimality Trade-Off

The results show a clear trade-off between computational efficiency and path optimality

GBFS prioritises nodes based only on their estimated distance to the goal, without considering how far the robot has already travelled. This explains why GBFS can find a solution quickly without necessarily finding the shortest path.

A* considers both the accumulated cost and the estimated remaining distance. It therefore maintains path optimality while reducing the number of expanded nodes compared to BFS on average.

In a real warehouse, longer paths COULD lead to increased travel time and energy consumption, though this is not measured in this experiment. Although GBFS reduces planning time, this advantage may be outweighed by the additional distance the robot must travel.

Again; the decrease in the optimality gap at 40% obstacle density should be interpreted with caution because very few maps were solvable.

Overall, the results support H2.

### Qualitative comparison

The qualitative comparison illustrates the findings from RQ1 and RQ2. BFS explores a large part of the warehouse, while GBFS seraches more directly towards the goal but takes a longer route. A* explores a smaller area than BFS while maintaining path optimality.

This is a selected example and should not be generalised to all warehouse layouts.

## 8. Conclusion

- **Answer to RQ(s):** [TODO]
- **Key takeaway:** [TODO]

## Reproducibility Checklist

- [ ] Public repository link included
- [ ] README includes setup (e.g. dependencies) + run instructions
- [ ] Each member has non-trivial commits
- [ ] Presentation slides

## 9. References

## References

[1] Russell, S. J., & Norvig, P. Artificial Intelligence: A Modern Approach. 4th edition, Pearson, Chapter 3: Solving Problems by Searching.

[2] Hart, P. E., Nilsson, N. J., & Raphael, B. (1968). A Formal Basis for the Heuristic Determination of Minimum Cost Paths. IEEE Transactions on Systems Science and Cybernetics, 4(2), 100–107. https://doi.org/10.1109/TSSC.1968.300136