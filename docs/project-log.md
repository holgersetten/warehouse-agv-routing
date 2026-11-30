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

## 2. Related Work / Background

- Summarize key references needed to understand the problem.
- Explain if and how your work differs (problem setting,
  method, evaluation, constraints, etc.).

## 3. Problem Definition

Clearly define the computational problem you are solving.

- **Assumptions:** [TODO]
- **Objective / cost function:** [TODO]
- **Baselines (if any):** [TODO]

If applicable, provide a formalization (e.g., state space,
action set, transition model, reward/cost, termination
condition).

## 4. Method

Describe what you implemented and why.

- **Approach overview:** [TODO]
- **Algorithms / models:** [TODO]
- **Key design choices (and rationale):** [TODO]
- **Hyperparameters / settings:** [TODO]

### Descision 01 - Warehouse layout

I will initially implement a grid environment with randomly distributed obstacles.

Rationale:
- Lower initial implementation complexity.
- Direct control over density.
- Easier testing and verification of search algorithms.
- Reproducible experimental conditions.

The environment will be designed independently of the map generation method, allowing structured warehouse layouts to be introduced later.

Structured layouts are a planned extension, not part of the initial implementation.

## 5. Experimental Setup

Explain how you test your method.

- **Data / simulation environment:** [TODO]
- **Train/validation/test split (if relevant):** [TODO]
- **Metrics (and why they answer the research question):** [TODO]
- **Protocol (number of runs, time limits, stopping criteria):** [TODO]
- **Hardware / runtime environment (optional but useful):** [TODO]

## 6. Results

Present results with figures and/or tables.

- **Main results:** [TODO]
- **Ablations / comparisons** (ablation=remove a component
  of the system to check its impact): [TODO]
- **Failure cases:** [TODO]

Include at least one plot/table that directly addresses
each research question.

## 7. Discussion

Interpret the results.

- What do the results mean for the research question(s)?
- What behaviors surprised you?

## 8. Conclusion

- **Answer to RQ(s):** [TODO]
- **Key takeaway:** [TODO]

## Reproducibility Checklist

- [ ] Public repository link included
- [ ] README includes setup (e.g. dependencies) + run instructions
- [ ] Each member has non-trivial commits
- [ ] Presentation slides