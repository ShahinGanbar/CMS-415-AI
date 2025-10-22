# AI Homework 1: A* Search and CSP

Two classic AI algorithms implemented in Python.

## Problem 1: A* Search
Pathfinding algorithm that finds the shortest route between two points.

**Run it:**
```bash
cd Problem1_Astar
python run_astar.py astar_small.txt
```

**What it does:**
- Compares UCS, A* with Euclidean distance, and A* with Manhattan distance
- Shows path, cost, and performance stats

## Problem 2: Graph Coloring CSP
Solves the graph coloring problem using constraint satisfaction.

**Run it:**
```bash
cd Problem2_CSP
python run_csp.py csp_small.txt
```

**What it does:**
- Colors a graph with the minimum number of colors
- Uses AC-3, MRV, and LCV heuristics

## Setup

**Requirements:**
- Python 3.11.9
- Virtual environment (venv)

**Installation:**
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```
