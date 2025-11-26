"""
Generalized Tic-Tac-Toe with Minimax and Alpha-Beta Pruning
Author: AI Agent
Date: November 2024

This module implements a generalized m×m Tic-Tac-Toe game with k-in-a-row win condition.
It includes both plain Minimax and Alpha-Beta pruning algorithms with move ordering.
"""

import copy
import time
from typing import List, Tuple, Optional, Dict


# ============================================================================
# GAME ENGINE - The rules of the game
# ============================================================================

def initial_state(m: int = 3, k: int = 3) -> Dict:
    """
    Create a fresh game board.
    
    Args:
        m: Board size (m×m grid)
        k: Number in a row needed to win
        
    Returns:
        A dictionary representing the game state with an empty board
    """
    return {
        'board': [[None for _ in range(m)] for _ in range(m)],
        'm': m,
        'k': k,
        'current_player': 'X'
    }


def player(state: Dict) -> str:
    """
    Figure out whose turn it is.
    
    Args:
        state: Current game state
        
    Returns:
        'X' or 'O' depending on whose turn it is
    """
    return state['current_player']


def actions(state: Dict) -> List[Tuple[int, int]]:
    """
    Get all legal moves - basically, all empty squares.
    
    Args:
        state: Current game state
        
    Returns:
        List of (row, col) tuples representing available moves
    """
    possible_moves = []
    for i in range(state['m']):
        for j in range(state['m']):
            if state['board'][i][j] is None:
                possible_moves.append((i, j))
    return possible_moves


def result(state: Dict, action: Tuple[int, int]) -> Dict:
    """
    Make a move and return the new game state.
    This doesn't modify the original state - it creates a new one.
    
    Args:
        state: Current game state
        action: The move to make as (row, col)
        
    Returns:
        New game state after making the move
    """
    row, col = action
    
    # Create a fresh copy so we don't mess up the original
    new_state = {
        'board': copy.deepcopy(state['board']),
        'm': state['m'],
        'k': state['k'],
        'current_player': 'O' if state['current_player'] == 'X' else 'X'
    }
    
    # Place the piece
    new_state['board'][row][col] = state['current_player']
    
    return new_state


def check_line(line: List, k: int) -> Optional[str]:
    """
    Check if there's k-in-a-row in a single line.
    
    Args:
        line: A list representing a row, column, or diagonal
        k: Number in a row needed to win
        
    Returns:
        'X' or 'O' if someone won, None otherwise
    """
    if len(line) < k:
        return None
    
    # Keep track of how many in a row we've seen
    count = 1
    current = line[0]
    
    for i in range(1, len(line)):
        if line[i] == current and current is not None:
            count += 1
            if count == k:
                return current  # We found a winner!
        else:
            # Reset the counter
            current = line[i]
            count = 1
    
    return None


def winner(state: Dict) -> Optional[str]:
    """
    Check if someone has won the game.
    We need to check all rows, columns, and diagonals for k-in-a-row.
    
    Args:
        state: Current game state
        
    Returns:
        'X' if X wins, 'O' if O wins, None if no winner yet
    """
    board = state['board']
    m = state['m']
    k = state['k']
    
    # Check all rows
    for i in range(m):
        w = check_line(board[i], k)
        if w:
            return w
    
    # Check all columns
    for j in range(m):
        column = [board[i][j] for i in range(m)]
        w = check_line(column, k)
        if w:
            return w
    
    # Check all possible diagonals (top-left to bottom-right)
    for start_row in range(m - k + 1):
        for start_col in range(m - k + 1):
            diagonal = []
            i = 0
            while start_row + i < m and start_col + i < m:
                diagonal.append(board[start_row + i][start_col + i])
                i += 1
            w = check_line(diagonal, k)
            if w:
                return w
    
    # Check all possible anti-diagonals (top-right to bottom-left)
    for start_row in range(m - k + 1):
        for start_col in range(k - 1, m):
            diagonal = []
            i = 0
            while start_row + i < m and start_col - i >= 0:
                diagonal.append(board[start_row + i][start_col - i])
                i += 1
            w = check_line(diagonal, k)
            if w:
                return w
    
    return None


def terminal(state: Dict) -> bool:
    """
    Check if the game is over (either someone won or board is full).
    
    Args:
        state: Current game state
        
    Returns:
        True if game is over, False otherwise
    """
    if winner(state) is not None:
        return True
    # Check if board is full
    return len(actions(state)) == 0


def utility(state: Dict) -> Optional[int]:
    """
    Get the score for a terminal state.
    
    Args:
        state: Current game state
        
    Returns:
        +1 if X wins, -1 if O wins, 0 for draw, None if game not over
    """
    w = winner(state)
    if w == 'X':
        return 1
    elif w == 'O':
        return -1
    elif terminal(state):
        return 0
    return None


# ============================================================================
# EVALUATION FUNCTION - For when we can't search all the way to the end
# ============================================================================

def evaluate_state(state: Dict) -> float:
    """
    Estimate how good a state is without searching to the end.
    Higher scores are better for X, lower scores are better for O.
    
    The idea: count how many potential k-in-a-rows each player has,
    and give more weight to ones that are closer to completion.
    
    Args:
        state: Current game state
        
    Returns:
        A score representing how favorable the position is
    """
    w = winner(state)
    if w == 'X':
        return 10000
    elif w == 'O':
        return -10000
    
    score = 0
    board = state['board']
    m = state['m']
    k = state['k']
    
    def evaluate_window(window: List) -> float:
        """Score a single k-length window."""
        x_count = window.count('X')
        o_count = window.count('O')
        empty = window.count(None)
        
        # If both players have pieces, this window is blocked
        if x_count > 0 and o_count > 0:
            return 0
        
        # Score based on how many pieces in the window
        # More pieces = exponentially better
        if x_count > 0:
            return pow(10, x_count)
        elif o_count > 0:
            return -pow(10, o_count)
        return 0
    
    # Check all possible k-length windows in rows
    for i in range(m):
        for j in range(m - k + 1):
            window = board[i][j:j + k]
            score += evaluate_window(window)
    
    # Check all possible k-length windows in columns
    for j in range(m):
        for i in range(m - k + 1):
            window = [board[i + x][j] for x in range(k)]
            score += evaluate_window(window)
    
    # Check diagonal windows
    for i in range(m - k + 1):
        for j in range(m - k + 1):
            window = [board[i + x][j + x] for x in range(k)]
            score += evaluate_window(window)
    
    # Check anti-diagonal windows
    for i in range(m - k + 1):
        for j in range(k - 1, m):
            window = [board[i + x][j - x] for x in range(k)]
            score += evaluate_window(window)
    
    return score


# ============================================================================
# MINIMAX ALGORITHMS - The AI brain
# ============================================================================

def minimax(state: Dict, stats: Optional[Dict] = None) -> Tuple[float, Optional[Tuple[int, int]]]:
    """
    Plain Minimax algorithm - explores the entire game tree.
    Use this only for 3×3 boards where it's fast enough.
    
    Args:
        state: Current game state
        stats: Dictionary to track statistics (nodes explored)
        
    Returns:
        (best_value, best_move) tuple
    """
    if stats is None:
        stats = {'nodes': 0}
    
    stats['nodes'] += 1
    
    # If game is over, return the score
    if terminal(state):
        return utility(state), None
    
    is_maximizing = player(state) == 'X'
    best_value = float('-inf') if is_maximizing else float('inf')
    best_move = None
    
    # Sort moves for deterministic behavior
    moves = sorted(actions(state))
    
    for move in moves:
        new_state = result(state, move)
        value, _ = minimax(new_state, stats)
        
        if is_maximizing:
            if value > best_value or (value == best_value and best_move is None):
                best_value = value
                best_move = move
        else:
            if value < best_value or (value == best_value and best_move is None):
                best_value = value
                best_move = move
    
    return best_value, best_move


def minimax_ab(state: Dict, alpha: float = float('-inf'), beta: float = float('inf'),
               stats: Optional[Dict] = None) -> Tuple[float, Optional[Tuple[int, int]]]:
    """
    Minimax with Alpha-Beta pruning - much faster than plain Minimax!
    Prunes branches that won't affect the final decision.
    
    Args:
        state: Current game state
        alpha: Best value for maximizer found so far
        beta: Best value for minimizer found so far
        stats: Dictionary to track statistics (nodes explored, branches pruned)
        
    Returns:
        (best_value, best_move) tuple
    """
    if stats is None:
        stats = {'nodes': 0, 'pruned': 0}
    
    stats['nodes'] += 1
    
    if terminal(state):
        return utility(state), None
    
    is_maximizing = player(state) == 'X'
    best_value = float('-inf') if is_maximizing else float('inf')
    best_move = None
    
    moves = sorted(actions(state))
    
    for move in moves:
        new_state = result(state, move)
        value, _ = minimax_ab(new_state, alpha, beta, stats)
        
        if is_maximizing:
            if value > best_value or (value == best_value and best_move is None):
                best_value = value
                best_move = move
            alpha = max(alpha, best_value)
        else:
            if value < best_value or (value == best_value and best_move is None):
                best_value = value
                best_move = move
            beta = min(beta, best_value)
        
        # Alpha-Beta pruning happens here!
        if beta <= alpha:
            stats['pruned'] += 1
            break
    
    return best_value, best_move


def minimax_depth_limited(state: Dict, depth: int, 
                          alpha: float = float('-inf'), 
                          beta: float = float('inf'),
                          use_ordering: bool = False,
                          stats: Optional[Dict] = None) -> Tuple[float, Optional[Tuple[int, int]]]:
    """
    Minimax with depth limit - for larger boards where we can't search everything.
    Uses evaluation function when depth limit is reached.
    
    Args:
        state: Current game state
        depth: How many moves ahead to search
        alpha: Best value for maximizer
        beta: Best value for minimizer
        use_ordering: Whether to use move ordering heuristic
        stats: Dictionary to track statistics
        
    Returns:
        (best_value, best_move) tuple
    """
    if stats is None:
        stats = {'nodes': 0, 'pruned': 0}
    
    stats['nodes'] += 1
    
    # Stop if game over or depth limit reached
    if terminal(state) or depth == 0:
        u = utility(state)
        return (u * 10000 if u is not None else evaluate_state(state)), None
    
    is_maximizing = player(state) == 'X'
    best_value = float('-inf') if is_maximizing else float('inf')
    best_move = None
    
    moves = actions(state)
    
    # Move ordering: try promising moves first for better pruning
    if use_ordering:
        center = state['m'] // 2
        # Prioritize center, then corners, then edges
        moves = sorted(moves, key=lambda m: abs(m[0] - center) + abs(m[1] - center))
    else:
        moves = sorted(moves)
    
    for move in moves:
        new_state = result(state, move)
        value, _ = minimax_depth_limited(new_state, depth - 1, alpha, beta, use_ordering, stats)
        
        if is_maximizing:
            if value > best_value or (value == best_value and best_move is None):
                best_value = value
                best_move = move
            alpha = max(alpha, best_value)
        else:
            if value < best_value or (value == best_value and best_move is None):
                best_value = value
                best_move = move
            beta = min(beta, best_value)
        
        if beta <= alpha:
            stats['pruned'] += 1
            break
    
    return best_value, best_move


# ============================================================================
# DISPLAY AND USER INTERFACE
# ============================================================================

def display_board(state: Dict) -> None:
    """
    Print the board in a nice, readable format.
    
    Args:
        state: Current game state
    """
    board = state['board']
    m = state['m']
    
    print()
    # Print column numbers
    print("   ", end="")
    for j in range(m):
        print(f" {j}  ", end="")
    print()
    
    # Print separator
    print("   " + "----" * m)
    
    # Print rows
    for i in range(m):
        print(f"{i} |", end="")
        for j in range(m):
            cell = board[i][j]
            if cell is None:
                print("   |", end="")
            else:
                print(f" {cell} |", end="")
        print()
        print("   " + "----" * m)
    print()


def get_human_move(state: Dict) -> Tuple[int, int]:
    """
    Ask the human player for their move.
    
    Args:
        state: Current game state
        
    Returns:
        (row, col) tuple representing the chosen move
    """
    available = actions(state)
    
    while True:
        try:
            move_input = input("Enter your move (row col): ").strip()
            row, col = map(int, move_input.split())
            
            if (row, col) in available:
                return (row, col)
            else:
                print("That square is taken or invalid. Try again.")
        except (ValueError, IndexError):
            print("Invalid input. Please enter two numbers separated by space (e.g., '0 1')")


def play_game(m: int = 3, k: int = 3, ai_player: str = 'O', 
              algorithm: str = 'ab', depth: int = 6, use_ordering: bool = True) -> None:
    """
    Main game loop - play against the AI!
    
    Args:
        m: Board size
        k: Win condition (k-in-a-row)
        ai_player: Which player the AI controls ('X' or 'O')
        algorithm: Which algorithm to use ('minimax', 'ab', or 'depth')
        depth: Search depth for depth-limited search
        use_ordering: Whether to use move ordering
    """
    state = initial_state(m, k)
    
    print("\n" + "="*50)
    print("  GENERALIZED TIC-TAC-TOE")
    print("="*50)
    print(f"Board: {m}x{m}, Win: {k}-in-a-row")
    print(f"You are '{('X' if ai_player == 'O' else 'O')}', AI is '{ai_player}'")
    print(f"Algorithm: {algorithm.upper()}" + (f" (depth={depth})" if algorithm == 'depth' else ""))
    print("="*50)
    
    display_board(state)
    
    while not terminal(state):
        current = player(state)
        
        if current == ai_player:
            print(f"AI ({ai_player}) is thinking...")
            start_time = time.time()
            stats = {'nodes': 0, 'pruned': 0}
            
            # Choose algorithm
            if m == 3 and k == 3 and algorithm == 'minimax':
                _, move = minimax(state, stats)
            elif m == 3 and k == 3 and algorithm == 'ab':
                _, move = minimax_ab(state, stats=stats)
            else:
                _, move = minimax_depth_limited(state, depth, use_ordering=use_ordering, stats=stats)
            
            elapsed = time.time() - start_time
            
            print(f"AI chose: {move}")
            print(f"Time: {elapsed:.2f}s | Nodes: {stats['nodes']} | Pruned: {stats['pruned']}")
            
            state = result(state, move)
        else:
            print(f"Your turn ({current}):")
            move = get_human_move(state)
            state = result(state, move)
        
        display_board(state)
    
    # Game over!
    w = winner(state)
    print("\n" + "="*50)
    if w:
        if w == ai_player:
            print(f"AI wins! ({w})")
        else:
            print(f"You win! ({w})")
    else:
        print("It's a draw!")
    print("="*50 + "\n")


def run_tests() -> None:
    """
    Run some basic tests to make sure everything works correctly.
    """
    print("\nRunning tests...\n")
    
    # Test 1: Check that Minimax and Alpha-Beta give same results on 3x3
    print("Test 1: Minimax vs Alpha-Beta equivalence")
    test_state = initial_state(3, 3)
    test_state = result(test_state, (1, 1))  # X in center
    
    stats_mm = {'nodes': 0}
    stats_ab = {'nodes': 0, 'pruned': 0}
    
    _, move_mm = minimax(test_state, stats_mm)
    _, move_ab = minimax_ab(test_state, stats=stats_ab)
    
    if move_mm == move_ab:
        print(f"PASS - Both chose {move_mm}")
        print(f"   Minimax nodes: {stats_mm['nodes']}")
        print(f"   Alpha-Beta nodes: {stats_ab['nodes']} (pruned: {stats_ab['pruned']})")
    else:
        print(f"FAIL - Minimax chose {move_mm}, Alpha-Beta chose {move_ab}")
    
    # Test 2: Check winner detection
    print("\nTest 2: Winner detection")
    test_state = initial_state(3, 3)
    test_state['board'] = [
        ['X', 'X', 'X'],
        ['O', 'O', None],
        [None, None, None]
    ]
    
    w = winner(test_state)
    if w == 'X':
        print("PASS - Correctly detected X wins")
    else:
        print(f"FAIL - Expected X, got {w}")
    
    # Test 3: Check terminal state
    print("\nTest 3: Terminal state detection")
    if terminal(test_state):
        print("PASS - Correctly detected terminal state")
    else:
        print("FAIL - Should be terminal")
    
    print("\nTests complete!\n")


def main_menu() -> None:
    """
    Main menu for the game.
    """
    while True:
        print("\n" + "="*50)
        print("  GENERALIZED TIC-TAC-TOE")
        print("="*50)
        print("1. Play 3x3 (Classic)")
        print("2. Play 4x4 (k=3)")
        print("3. Play 5x5 (k=4)")
        print("4. Custom game")
        print("5. Run tests")
        print("6. Exit")
        print("="*50)
        
        choice = input("Choose an option: ").strip()
        
        if choice == '1':
            play_game(3, 3, 'O', 'ab', use_ordering=True)
        elif choice == '2':
            play_game(4, 3, 'O', 'depth', depth=6, use_ordering=True)
        elif choice == '3':
            play_game(5, 4, 'O', 'depth', depth=5, use_ordering=True)
        elif choice == '4':
            try:
                m = int(input("Board size (m): "))
                k = int(input("Win condition (k): "))
                ai = input("AI plays as (X/O): ").upper()
                if ai not in ['X', 'O']:
                    ai = 'O'
                
                if m == 3 and k == 3:
                    algo = input("Algorithm (minimax/ab): ").lower()
                    if algo not in ['minimax', 'ab']:
                        algo = 'ab'
                    play_game(m, k, ai, algo)
                else:
                    depth = int(input("Search depth (3-10): "))
                    play_game(m, k, ai, 'depth', depth, use_ordering=True)
            except ValueError:
                print("Invalid input!")
        elif choice == '5':
            run_tests()
        elif choice == '6':
            print("\nThanks for playing!\n")
            break
        else:
            print("Invalid choice!")


# ============================================================================
# ENTRY POINT
# ============================================================================

if __name__ == "__main__":
    main_menu()