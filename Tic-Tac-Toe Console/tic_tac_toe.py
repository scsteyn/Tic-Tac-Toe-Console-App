import tkinter as tk
from tkinter import messagebox

window = tk.Tk()
window.title("Tic Tac Toe")
window.geometry("300x350")

current_player = "X"
board = [""] * 9 
buttons = []

def check_winner():
    winning_combinations = [
        [0, 1, 2],
        [3, 4, 5],
        [6, 7, 8],
        [0, 3, 6],
        [1, 4, 7],
        [2, 5, 8],
        [0, 4, 8],
        [2, 4, 6],
    ]

    for combo in winning_combinations:
        a, b, c = combo

        if board[a] == board[b] == board[c] != "":
            return board[a]
        
    return None
    
def button_click(index):
    global current_player

    if board[index] != "":
        return

    board[index] = current_player
    buttons[index] ["text"] = current_player

    winner = check_winner()

    if winner:
        messagebox.showinfo("Winner", f"player {winner} wins!")
        reset_game()
        return

    if "" not in board:
        messagebox.showinfo("Draw", "It's a draw!")
        reset_game()
        return

    if current_player == "X":
        current_player = "O"
    else:
         current_player = "X"

def reset_game():
    global current_player

    current_player = "X"

    for i in range(9):
        board[i] = ""
        buttons[i]["text"] = ""

for i in range(9):
    button = tk.Button(
        window,
        text="",
        font=("Arial", 24),
        width=5,
        height=2,
        command=lambda i=i: button_click(i)
    )

    button.grid(row=i//3, column=i%3)
    buttons.append(button)

window.mainloop()