

# =====================================================
# REEK MANDAL - TIC TAC TOE CHALLENGE
# Version 2.1
# Created by: REEK MANDAL
# NARULA INSTITUTE OF TECHNOLOGY
# Python GUI Game
# =====================================================

import tkinter as tk
from tkinter import messagebox

# GAME SETTINGS
SIZE = 5
WIN_LENGTH = 4

# COLORS
BG = "#101827"
CELL = "#263449"
CYAN = "#22D3EE"
PURPLE = "#C084FC"
GREEN = "#4ADE80"
GOLD = "#FACC15"

# MAIN WINDOW
root = tk.Tk()
root.title("REEK MANDAL | TIC TAC TOE CHALLENGE")
root.geometry("600x760")
root.resizable(False, False)
root.configure(bg=BG)

# GAME VARIABLES
board = [""] * (SIZE * SIZE)
current_player = "X"
game_over = False

scores = {"X": 0, "O": 0}
buttons = []


# CHECK WINNER
def check_winner():

    directions = [
        (0, 1),    # Horizontal
        (1, 0),    # Vertical
        (1, 1),    # Diagonal
        (1, -1)    # Anti-diagonal
    ]

    for row in range(SIZE):
        for col in range(SIZE):

            index = row * SIZE + col
            player = board[index]

            if player == "":
                continue

            for dr, dc in directions:

                positions = []

                for step in range(WIN_LENGTH):

                    r = row + dr * step
                    c = col + dc * step

                    if 0 <= r < SIZE and 0 <= c < SIZE:
                        positions.append(r * SIZE + c)

                if len(positions) == WIN_LENGTH:

                    if all(board[p] == player for p in positions):
                        return player, positions

    return None, []


# UPDATE SCORE
def update_score():

    score_label.config(
        text=f"PLAYER X: {scores['X']}     PLAYER O: {scores['O']}"
    )


# MAKE MOVE
def make_move(index):

    global current_player, game_over

    if game_over or board[index] != "":
        return

    board[index] = current_player

    color = CYAN if current_player == "X" else PURPLE

    buttons[index].config(
        text=current_player,
        fg=color,
        disabledforeground=color,
        state="disabled"
    )

    winner, winning_positions = check_winner()

    if winner:

        game_over = True
        scores[winner] += 1

        for position in winning_positions:
            buttons[position].config(
                bg=GREEN,
                disabledforeground=BG
            )

        status_label.config(
            text=f"PLAYER {winner} WINS!",
            fg=GREEN
        )

        update_score()

        messagebox.showinfo(
            "CHAMPION!",
            f"Congratulations Player {winner}!\nYou won the challenge!"
        )

        return

    if "" not in board:

        game_over = True

        status_label.config(
            text="MATCH DRAW!",
            fg=GOLD
        )

        messagebox.showinfo(
            "GAME OVER",
            "The board is full. Match Draw!"
        )

        return

    current_player = "O" if current_player == "X" else "X"

    status_label.config(
        text=f"PLAYER {current_player}'S TURN",
        fg=CYAN if current_player == "X" else PURPLE
    )


# RESTART ROUND
def restart_game():

    global board, current_player, game_over

    board = [""] * (SIZE * SIZE)
    current_player = "X"
    game_over = False

    for button in buttons:

        button.config(
            text="",
            state="normal",
            bg=CELL,
            fg="white",
            disabledforeground="white"
        )

    status_label.config(
        text="PLAYER X'S TURN",
        fg=CYAN
    )


# RESET SCORES
def new_game():

    if messagebox.askyesno(
        "NEW GAME",
        "Reset all scores and start again?"
    ):

        scores["X"] = 0
        scores["O"] = 0

        update_score()
        restart_game()



# HEADER
tk.Label(
    root,
    text="TIC TAC TOE",
    font=("Arial", 18, "bold"),
    bg=BG,
    fg="white"
).pack(pady=(10, 2))

tk.Label(
    root,
    text="DEVELOPED BY REEK MANDAL",
    font=("Arial", 15, "bold"),
    bg=BG,
    fg=CYAN
).pack(pady=2)

tk.Label(
    root,
    text="2nd YEAR 3RD SEMESTER PROJECT / NARULA INSTITUTE OF TECHNOLOGY",
    font=("Arial", 9, "bold"),
    bg=BG,
    fg=PURPLE
).pack(pady=2)


# GAME RULE
tk.Label(
    root,
    text="5 x 5 BOARD  |  CONNECT 4 TO WIN",
    font=("Arial", 11, "bold"),
    bg=BG,
    fg=GOLD
).pack(pady=8)

# SCOREBOARD
score_label = tk.Label(
    root,
    text="PLAYER X: 0     PLAYER O: 0",
    font=("Arial", 14, "bold"),
    bg="#1E293B",
    fg="white",
    pady=9
)

score_label.pack(fill="x", padx=55)

# STATUS
status_label = tk.Label(
    root,
    text="PLAYER X'S TURN",
    font=("Arial", 15, "bold"),
    bg=BG,
    fg=CYAN
)

status_label.pack(pady=8)


# =====================================================
# GAME BOARD - EXACTLY 5 ROWS AND 5 COLUMNS
# =====================================================

board_frame = tk.Frame(root, bg=BG)
board_frame.pack(pady=5)

for row in range(SIZE):

    for col in range(SIZE):

        index = row * SIZE + col

        button = tk.Button(
            board_frame,
            text="",
            font=("Arial", 10, "bold"),
            width=4,
            height=2,
            bg=CELL,
            fg="white",
            activebackground="#334155",
            relief="flat",
            cursor="hand2",
            command=lambda i=index: make_move(i)
        )

        button.grid(
            row=row,
            column=col,
            padx=3,
            pady=3
        )

        buttons.append(button)


# RESTART ROUND BUTTON
tk.Button(
    root,
    text="RESTART ROUND",
    font=("Arial", 11, "bold"),
    bg="#0891B2",
    fg="white",
    activebackground="#0E7490",
    relief="flat",
    cursor="hand2",
    command=restart_game,
    pady=8
).pack(fill="x", padx=110, pady=(8, 5))


# RESET SCORES BUTTON
tk.Button(
    root,
    text="RESET SCORES",
    font=("Arial", 10, "bold"),
    bg="#334155",
    fg="white",
    activebackground="#475569",
    relief="flat",
    cursor="hand2",
    command=new_game,
    pady=7
).pack(fill="x", padx=110, pady=4)


# CREATOR FOOTER
footer_frame = tk.Frame(root, bg=BG)
footer_frame.pack(side="bottom", fill="x", pady=8)


# START GAME
root.mainloop()
