"""
LAB 5: Tic-Tac-Toe Game
Course: IE475 - Artificial Intelligence (IIEE, PCSIR Karachi)
"""

# ---------------------------------------------------------------
# 1. Board Representation: 3x3 2D list
# ---------------------------------------------------------------
def new_board():
    return [[" " for _ in range(3)] for _ in range(3)]


# ---------------------------------------------------------------
# 2. Displaying the game board
# ---------------------------------------------------------------
def display(board):
    print("\n")
    for i, row in enumerate(board):
        print(" " + " | ".join(row))
        if i < 2:
            print("---+---+---")
    print("\n")


# ---------------------------------------------------------------
# 4. Validating moves
# ---------------------------------------------------------------
def valid_move(board, row, col):
    return 0 <= row < 3 and 0 <= col < 3 and board[row][col] == " "


# ---------------------------------------------------------------
# 5. Checking for win or draw
# ---------------------------------------------------------------
def check_winner(board):
    lines = (
        # rows
        [board[0][0], board[0][1], board[0][2]],
        [board[1][0], board[1][1], board[1][2]],
        [board[2][0], board[2][1], board[2][2]],
        # columns
        [board[0][0], board[1][0], board[2][0]],
        [board[0][1], board[1][1], board[2][1]],
        [board[0][2], board[1][2], board[2][2]],
        # diagonals
        [board[0][0], board[1][1], board[2][2]],
        [board[0][2], board[1][1], board[2][0]],
    )
    for line in lines:
        if line[0] != " " and line[0] == line[1] == line[2]:
            return line[0]            # 'X' or 'O'
    return None


def is_draw(board):
    return all(cell != " " for row in board for cell in row) and check_winner(board) is None


# ---------------------------------------------------------------
# 3. Player input
# ---------------------------------------------------------------
def get_move(player, board):
    while True:
        try:
            raw = input(f"Player {player}, enter row and column (1-3), "
                        f"e.g. '2 3': ")
            r, c = map(int, raw.split())
            if valid_move(board, r - 1, c - 1):
                return r - 1, c - 1
            print("Cell is already occupied or out of range. Try again.")
        except EOFError:
            return None            # no more input -> switch to auto game
        except ValueError:
            print("Invalid input. Enter two numbers between 1 and 3.")


# ---------------------------------------------------------------
# 7. Game loop
# ---------------------------------------------------------------
def auto_game():
    """Automatic demo (used when no interactive terminal is available):
       both players pick the first empty cell."""
    board = new_board()
    player = "X"
    print("\n=== AUTOMATIC DEMO GAME (no interactive input) ===")
    while True:
        move = next(((r, c) for r in range(3) for c in range(3)
                     if board[r][c] == " "), None)
        if move is None:
            display(board)
            print("It's a draw!")
            break
        board[move[0]][move[1]] = player
        display(board)
        winner = check_winner(board)
        if winner:
            print(f"Player {winner} wins!")
            break
        player = "O" if player == "X" else "X"


def play_game():
    board = new_board()
    player = "X"                       # 6. switching players each turn
    moves = 0

    while True:
        display(board)
        move = get_move(player, board)
        if move is None:
            print("No more input available -> switching to automatic demo.")
            auto_game()
            break
        row, col = move
        board[row][col] = player
        moves += 1

        winner = check_winner(board)
        if winner:
            display(board)
            print(f"*** Player {winner} wins in {moves} moves! ***")
            break
        if is_draw(board):
            display(board)
            print("*** It's a draw! ***")
            break

        player = "O" if player == "X" else "X"    # switch players


# ---------------------------------------------------------------
# 9. Testing - self-test of win/draw logic
# ---------------------------------------------------------------
def self_test():
    b = new_board()
    b[0][0] = b[0][1] = b[0][2] = "X"
    assert check_winner(b) == "X", "row win failed"

    b = new_board()
    b[0][0] = b[1][1] = b[2][2] = "O"
    assert check_winner(b) == "O", "diagonal win failed"

    b = new_board()
    b[0][0] = b[0][1] = b[1][1] = "X"
    assert check_winner(b) is None, "false win detected"

    full = [["X", "O", "X"], ["O", "X", "O"], ["O", "X", "O"]]
    assert check_winner(full) is None and is_draw(full), "draw failed"

    print("All self-tests passed OK (row win, diagonal win, no-win, draw)")


if __name__ == "__main__":
    self_test()
    print("\n=== TIC-TAC-TOE ===")
    play_game()
