# MIND

**Exploring intelligent systems from first principles.**

MIND is a personal computer science and machine learning learning project. Its aim is to understand the algorithms and mathematics behind intelligent systems by implementing small experiments in Python, inspecting their behaviour, and documenting what worked and what did not.

> Status: early-stage educational project. Not a production AI system.

## What's in the repository

| Area | Implementation | Status |
| --- | --- | --- |
| Gridworld | Legal movement, obstacles, rendering | Runnable demo |
| Graph search | BFS, DFS, Dijkstra, A* | Historical experiments; currently commented out |
| Linear regression | Mean squared error and gradient descent | Runnable demo |
| Logistic regression | Sigmoid, binary cross-entropy and gradient descent | Runnable demo |
| Neural networks | Forward pass and backpropagation | Planned, not implemented |

The regression examples use small hard-coded datasets and the Python standard library rather than ML frameworks. Training accuracy is not evidence of generalisation.

## Quick start

Requires Python 3.10 or newer. No third-party packages are required.

```bash
git clone https://github.com/drduck835/MIND.git
cd MIND
python search_algorithms/gridworld.py
python machine_learning/linear_regression.py
python machine_learning/logistic_regression.py
```

Use `python3` instead of `python` if that is how Python is installed on your system.

Run the small automated test suite:

```bash
python -m unittest discover -s tests -v
```

The tests cover movement, rendering, basic regression loss and classification evaluation. They do not establish correctness of the historical search experiments or generalisation of the trained models.

## Repository structure

```text
MIND/
├── README.md
├── .gitignore
├── search_algorithms/
│   └── gridworld.py
├── machine_learning/
│   ├── linear_regression.py
│   └── logistic_regression.py
├── tests/
│   └── test_examples.py
└── docs/
    └── EVIDENCE_LOG.md
```

## Learning evidence

The [evidence log](docs/EVIDENCE_LOG.md) records the original experiments, including debugging, path reconstruction and comparing search heuristics.

For example, one recorded A* experiment reported the same path cost as Dijkstra (13) with fewer explored nodes (12 versus 17). This is a historical observation from a particular grid, not a general performance benchmark.

## Next steps

- Refactor the historical search experiments into callable functions; handle unreachable goals and test path optimality.
- Separate regression training from prediction and evaluation, using explicit parameters rather than global state.
- Explore numerical stability and train/test splits.
- Derive and implement a small neural network after establishing the mathematical prerequisites.

## Development notes

The original learning history is retained in Git and in the evidence log. The repository organisation, documentation, small demo fixes and initial automated tests were assisted by ChatGPT. The search and regression experiments remain the original learning work, rather than being replaced with a generated library.
