def minimax(total, is_ai_turn, alpha, beta):

    # Terminal state: if someone reached 20 or more, they lose
    if total >= 20:
        if is_ai_turn:     # Human made the losing move
            return 1      # AI wins
        else:             # AI made the losing move
            return -1     # AI loses

    # AI's turn (Maximizer)
    if is_ai_turn:
        best = -float('inf')
        for move in [1, 2, 3]:
            score = minimax(total + move, False, alpha, beta)
            best = max(best, score)
            alpha = max(alpha, best)

            # Alpha-Beta Pruning
            if beta <= alpha:
                break

        return best

    # Human's turn (Minimizer)
    else:
        best = float('inf')
        for move in [1, 2, 3]:
            score = minimax(total + move, True, alpha, beta)
            best = min(best, score)
            beta = min(beta, best)

            # Alpha-Beta Pruning
            if beta <= alpha:
                break

        return best



# Game loop
total = 0

while True:
    # Human move
    human_move = int(input("Enter your move (1, 2, or 3): "))
    while human_move not in [1, 2, 3]:
        human_move = int(input("Invalid. Enter 1, 2, or 3: "))

    total += human_move
    print("Total after your move:", total)

    if total >= 20:
        print("You lose. AI wins.")
        break

    # AI move
    best_score = -float('inf')
    ai_move = 1

    for move in [1, 2, 3]:
        score = minimax(total + move, False, -float('inf'), float('inf'))
        if score > best_score:
            best_score = score
            ai_move = move

    total += ai_move
    print("AI adds", ai_move, "Total is now", total)

    if total >= 20:
        print("AI loses. You win.")
        break
