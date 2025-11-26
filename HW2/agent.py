"""
AI Agent logic.
"""

from .game import actions, result, terminal, utility, winner, player

def evaluate(state):
    """Heuristic evaluation for non-terminal states."""
    w = winner(state)
    if w == 'X': return 10000
    if w == 'O': return -10000
    
    score = 0
    board = state['board']
    m = state['m']
    k = state['k']
    
    def score_window(window):
        x = window.count('X')
        o = window.count('O')
        
        if x > 0 and o > 0: return 0
        if x > 0: return 10 ** x
        if o > 0: return -(10 ** o)
        return 0
    
    # Rows
    for r in range(m):
        for c in range(m - k + 1):
            score += score_window(board[r][c:c+k])
            
    # Cols
    for c in range(m):
        for r in range(m - k + 1):
            col = [board[r+i][c] for i in range(k)]
            score += score_window(col)
            
    # Diagonals
    for r in range(m - k + 1):
        for c in range(m - k + 1):
            d = [board[r+i][c+i] for i in range(k)]
            score += score_window(d)
            
    # Anti-diagonals
    for r in range(m - k + 1):
        for c in range(k - 1, m):
            d = [board[r+i][c-i] for i in range(k)]
            score += score_window(d)
            
    return score

def minimax(state, stats=None):
    """Standard Minimax."""
    if stats is None: stats = {'nodes': 0}
    stats['nodes'] += 1
    
    if terminal(state):
        return utility(state), None
    
    is_max = player(state) == 'X'
    best_val = float('-inf') if is_max else float('inf')
    best_move = None
    
    for move in sorted(actions(state)):
        val, _ = minimax(result(state, move), stats)
        
        if is_max:
            if val > best_val:
                best_val = val
                best_move = move
        else:
            if val < best_val:
                best_val = val
                best_move = move
                
    return best_val, best_move

def minimax_ab(state, alpha=float('-inf'), beta=float('inf'), stats=None):
    """Minimax with Alpha-Beta pruning."""
    if stats is None: stats = {'nodes': 0, 'pruned': 0}
    stats['nodes'] += 1
    
    if terminal(state):
        return utility(state), None
    
    is_max = player(state) == 'X'
    best_val = float('-inf') if is_max else float('inf')
    best_move = None
    
    for move in sorted(actions(state)):
        val, _ = minimax_ab(result(state, move), alpha, beta, stats)
        
        if is_max:
            if val > best_val:
                best_val = val
                best_move = move
            alpha = max(alpha, best_val)
        else:
            if val < best_val:
                best_val = val
                best_move = move
            beta = min(beta, best_val)
            
        if beta <= alpha:
            stats['pruned'] += 1
            break
            
    return best_val, best_move

def minimax_depth(state, depth, alpha=float('-inf'), beta=float('inf'), ordering=False, stats=None):
    """Depth-limited Minimax with Alpha-Beta."""
    if stats is None: stats = {'nodes': 0, 'pruned': 0}
    stats['nodes'] += 1
    
    if terminal(state) or depth == 0:
        u = utility(state)
        return (u * 10000 if u is not None else evaluate(state)), None
        
    is_max = player(state) == 'X'
    best_val = float('-inf') if is_max else float('inf')
    best_move = None
    
    moves = actions(state)
    if ordering:
        center = state['m'] // 2
        moves.sort(key=lambda m: abs(m[0]-center) + abs(m[1]-center))
    else:
        moves.sort()
        
    for move in moves:
        val, _ = minimax_depth(result(state, move), depth-1, alpha, beta, ordering, stats)
        
        if is_max:
            if val > best_val:
                best_val = val
                best_move = move
            alpha = max(alpha, best_val)
        else:
            if val < best_val:
                best_val = val
                best_move = move
            beta = min(beta, best_val)
            
        if beta <= alpha:
            stats['pruned'] += 1
            break
            
    return best_val, best_move
