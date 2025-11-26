"""
Main game loop.
"""

import time
from .game import initial_state, player, result, terminal, winner, actions
from .agent import minimax, minimax_ab, minimax_depth
from .tests import run_tests

def display_board(state):
    """Prints the board."""
    board = state['board']
    m = state['m']
    
    print()
    print("   ", end="")
    for j in range(m):
        print(f" {j}  ", end="")
    print()
    
    print("   " + "----" * m)
    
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

def get_human_move(state):
    """Gets a valid move from the user."""
    available = actions(state)
    
    while True:
        try:
            txt = input("Enter move (row col): ").strip()
            r, c = map(int, txt.split())
            
            if (r, c) in available:
                return (r, c)
            print("Invalid move.")
        except:
            print("Enter two numbers (e.g. '1 2').")

def play_game(m=3, k=3, ai_player='O', algo='ab', depth=6, ordering=True):
    """Main game loop."""
    state = initial_state(m, k)
    
    print(f"\nGeneralized Tic-Tac-Toe ({m}x{m}, k={k})")
    print(f"AI: {ai_player}, Algo: {algo}")
    
    display_board(state)
    
    while not terminal(state):
        curr = player(state)
        
        if curr == ai_player:
            print(f"AI ({ai_player}) thinking...")
            t0 = time.time()
            stats = {'nodes': 0, 'pruned': 0}
            
            if m == 3 and k == 3 and algo == 'minimax':
                _, move = minimax(state, stats)
            elif m == 3 and k == 3 and algo == 'ab':
                _, move = minimax_ab(state, stats=stats)
            else:
                _, move = minimax_depth(state, depth, ordering=ordering, stats=stats)
            
            dt = time.time() - t0
            print(f"AI chose: {move} ({dt:.2f}s, {stats['nodes']} nodes)")
            
            state = result(state, move)
        else:
            print(f"Your turn ({curr}):")
            move = get_human_move(state)
            state = result(state, move)
        
        display_board(state)
    
    w = winner(state)
    if w:
        print(f"Winner: {w}!")
    else:
        print("Draw!")

def main_menu():
    while True:
        print("\n1. 3x3 Classic")
        print("2. 4x4 (k=3)")
        print("3. 5x5 (k=4)")
        print("4. Custom")
        print("5. Tests")
        print("6. Exit")
        
        choice = input("Choice: ").strip()
        
        if choice == '1':
            play_game(3, 3, 'O', 'ab')
        elif choice == '2':
            play_game(4, 3, 'O', 'depth', 6)
        elif choice == '3':
            play_game(5, 4, 'O', 'depth', 5)
        elif choice == '4':
            try:
                m = int(input("Size (m): "))
                k = int(input("Win (k): "))
                ai = input("AI (X/O): ").upper()
                if ai not in ['X', 'O']: ai = 'O'
                
                if m == 3 and k == 3:
                    algo = input("Algo (minimax/ab): ").lower()
                    if algo not in ['minimax', 'ab']: algo = 'ab'
                    play_game(m, k, ai, algo)
                else:
                    d = int(input("Depth: "))
                    play_game(m, k, ai, 'depth', d)
            except:
                print("Invalid input.")
        elif choice == '5':
            run_tests()
        elif choice == '6':
            break

if __name__ == "__main__":
    main_menu()
