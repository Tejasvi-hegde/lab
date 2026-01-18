# Tic-Tac-Toe using DFS (Minimax)

import math

# Create empty board
board = [[' ' for _ in range(3)] for _ in range(3)]

# Print board
def print_board():
    print("\nCurrent Board:")
    for row in board:
        print("|", " | ".join(row), "|")

# Check winner
def check_winner():
    # Rows and columns
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] != ' ':
            return board[i][0]
        if board[0][i] == board[1][i] == board[2][i] != ' ':
            return board[0][i]

    # Diagonals
    if board[0][0] == board[1][1] == board[2][2] != ' ':
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] != ' ':
        return board[0][2]

    # Draw
    for row in board:
        if ' ' in row:
            return None
    return 'Draw'

# DFS Minimax Algorithm
def minimax(is_max):
    result = check_winner()
    if result == 'X':
        return 1
    if result == 'O':
        return -1
    if result == 'Draw':
        return 0

    if is_max:  # AI turn (X)
        best = -math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == ' ':
                    board[i][j] = 'X'
                    score = minimax(False)
                    board[i][j] = ' '
                    best = max(best, score)
        return best
    else:  # Human turn (O)
        best = math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == ' ':
                    board[i][j] = 'O'
                    score = minimax(True)
                    board[i][j] = ' '
                    best = min(best, score)
        return best

# Find best move for AI
def best_move():
    best_score = -math.inf
    move = (-1, -1)

    for i in range(3):
        for j in range(3):
            if board[i][j] == ' ':
                board[i][j] = 'X'
                score = minimax(False)
                board[i][j] = ' '
                if score > best_score:
                    best_score = score
                    move = (i, j)

    return move

# Main Game Loop
print("Tic-Tac-Toe Game")
print("You are O, AI is X")

while True:
    print_board()

    # Human move
    row = int(input("Enter row (0-2): "))
    col = int(input("Enter col (0-2): "))

    if board[row][col] != ' ':
        print("Invalid move! Try again.")
        continue

    board[row][col] = 'O'

    if check_winner():
        break

    # AI move
    ai_row, ai_col = best_move()
    board[ai_row][ai_col] = 'X'
    print("\nAI played at:", ai_row, ai_col)

    if check_winner():
        break

# Final result
print_board()
winner = check_winner()

if winner == 'Draw':
    print("\nGame Draw!")
else:
    print("\nWinner:", winner)
