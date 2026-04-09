# 🧠 Artificial Intelligence: Algorithms & Implementations

Welcome to my Artificial Intelligence coursework repository. This project serves as a comprehensive, living portfolio of fundamental and advanced AI algorithms implemented in Python. 

Rather than relying on black-box libraries, these modules are built from scratch to demonstrate a deep, mathematical, and programmatic understanding of how artificial agents perceive environments, make decisions, and learn from data.

## Course Directory & Syllabus

The repository is structured into distinct modules, following a standard university-level AI progression:

### [Module 1: Search & Pathfinding](./01_Search)
Algorithms that explore state spaces to find optimal paths or solutions.
* **Projects:** * 🚁 **Autonomous Drone Delivery:** Implemented Uninformed (DFS, BFS) and Informed (UCS, A*) search algorithms to optimize drone logistics in a dynamic city graph.
* **Concepts:** Heuristics, state spaces, frontier management, optimality vs. completeness.

### [Module 2: Adversarial Search & Games](./02_Adversarial_Search) *(Coming Soon)*
Algorithms designed to make optimal decisions in multi-agent environments against opponents.
* **Planned Implementations:** Minimax, Alpha-Beta Pruning, Expectimax.
* **Concepts:** Zero-sum games, game trees, evaluation functions.

### [Module 3: Constraint Satisfaction Problems](./03_CSPs) *(Coming Soon)*
Solving problems defined by strict constraints rather than cost-based goals.
* **Planned Implementations:** Backtracking search, Arc Consistency (AC-3), Forward Checking.
* **Concepts:** Variables, domains, constraint propagation, map coloring.

### [Module 4: Reinforcement Learning](./04_Reinforcement_Learning) *(Coming Soon)*
Agents learning optimal policies through trial, error, and delayed rewards.
* **Planned Implementations:** Markov Decision Processes (MDPs), Value Iteration, Q-Learning.
* **Concepts:** Bellman equations, exploration vs. exploitation, discount factors.

### [Module 5: Machine Learning Foundations](./05_Machine_Learning) *(Coming Soon)*
Basic statistical models and neural architectures.
* **Planned Implementations:** Perceptrons, Naive Bayes classifiers, K-Means clustering.
* **Concepts:** Classification, regression, feature extraction, gradient descent.

---

## Getting Started

### Prerequisites
* Python 3.9+
* Built-in libraries (`heapq`, `collections`, `math`)
* Specific modules may require standard data science packages in the future (e.g., `numpy`, `matplotlib`).

### Repository Structure
```text
artificial-intelligence-coursework/
│
├── 01_Search/
│   ├── drone_delivery/
│   │   ├── assignment_starter_code.py  # Main execution script
│   │   └── mazeanimate.py              # Visualizer for grid search
│   └── README.md                       # Module 1 specific details
│
├── 02_Adversarial_Search/
│   └── README.md
│
├── requirements.txt
└── README.md                           # This file
