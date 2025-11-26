# Generalized Tic-Tac-Toe

Adversarial search agent for Generalized Tic-Tac-Toe (m×m board, k-in-a-row).

## Usage

**Play:**
```bash
python -m HW2.main
```

**Test:**
```bash
python -m HW2.tests
```

## Structure

-   `game.py`: Rules and state.
-   `agent.py`: Minimax, Alpha-Beta, Heuristics.
-   `main.py`: Game loop and UI.
-   `tests.py`: Unit tests.

## Algorithms

-   **Minimax:** Optimal for 3x3.
-   **Alpha-Beta:** Faster optimal search.
-   **Depth-Limited:** For m > 3.
-   **Ordering:** Prioritizes center moves.

## Report

### 3x3 (k=3)
Alpha-Beta is much faster than Minimax (~18k vs ~550k nodes) but makes the same moves.

### 4x4 (k=3)
Move ordering helps significantly. At depth 6, it reduces nodes from ~500k to ~80k.
