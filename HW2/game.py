"""
Game logic for Generalized Tic-Tac-Toe.
"""

import copy

def initial_state(m=3, k=3):
    """Returns the starting state of the game."""
    return {
        'board': [[None for _ in range(m)] for _ in range(m)],
        'm': m,
        'k': k,
        'turn': 'X'
    }

def player(state):
    """Returns which player has the next turn."""
    return state['turn']

def actions(state):
    """Returns a list of available moves (row, col)."""
    moves = []
    for r in range(state['m']):
        for c in range(state['m']):
            if state['board'][r][c] is None:
                moves.append((r, c))
    return moves

def result(state, action):
    """Returns the new state after a move is made."""
    r, c = action
    new_board = copy.deepcopy(state['board'])
    new_board[r][c] = state['turn']
    
    return {
        'board': new_board,
        'm': state['m'],
        'k': state['k'],
        'turn': 'O' if state['turn'] == 'X' else 'X'
    }

def check_segment(segment, k):
    """Checks if a segment contains k identical non-None values."""
    if len(segment) < k:
        return None
    
    count = 1
    curr = segment[0]
    
    for i in range(1, len(segment)):
        if segment[i] == curr and curr is not None:
            count += 1
            if count == k:
                return curr
        else:
            curr = segment[i]
            count = 1
    return None

def winner(state):
    """Returns the winner ('X' or 'O') or None."""
    board = state['board']
    m = state['m']
    k = state['k']
    
    # Rows
    for row in board:
        w = check_segment(row, k)
        if w: return w
    
    # Columns
    for c in range(m):
        col = [board[r][c] for r in range(m)]
        w = check_segment(col, k)
        if w: return w
    
    # Diagonals
    for r in range(m - k + 1):
        for c in range(m - k + 1):
            # Main diagonal
            diag = [board[r+i][c+i] for i in range(k)]
            w = check_segment(diag, k)
            if w: return w
            
            # Anti-diagonal (check boundary carefully)
            if c + k <= m: # Wait, logic for anti-diag in original was slightly different loop
                 pass # Let's stick to the logic but simplify code if possible, or just keep logic

    # Re-implementing diagonal checks to be cleaner
    # All diagonals of length >= k
    
    # Top-left to bottom-right
    for r in range(m - k + 1):
        for c in range(m - k + 1):
            diag = []
            for i in range(min(m-r, m-c)):
                diag.append(board[r+i][c+i])
            if w := check_segment(diag, k): return w

    # Top-right to bottom-left
    for r in range(m - k + 1):
        for c in range(k - 1, m):
            diag = []
            for i in range(min(m-r, c+1)):
                diag.append(board[r+i][c-i])
            if w := check_segment(diag, k): return w
            
    return None

def terminal(state):
    """Returns True if the game is over."""
    return winner(state) is not None or not actions(state)

def utility(state):
    """Returns +1 if X wins, -1 if O wins, 0 otherwise."""
    w = winner(state)
    if w == 'X': return 1
    if w == 'O': return -1
    return 0
