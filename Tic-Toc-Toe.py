import tkinter as tk
from tkinter import messagebox
import random

# Window setup
root = tk.Tk()
root.title(" Tic-Tac-Toe: Human vs Computer")
root.config(bg="#1A1A1A")

# Game variables
player = "X"  
computer = "O"
board = [""] * 9
buttons = []

# Colors
colors = {
    "X": "#FF6B6B",   
    "O": "#4ECDC4",   
    "bg": "#2F2F2F",
    "hover": "#3C3C3C",
    "win": "#FFD700"  
}

# Winning combinations

wins = [(0,1,2), (3,4,5), (6,7,8),
        (0,3,6), (1,4,7), (2,5,8),
        (0,4,8), (2,4,6)]

#  Game Logic 

def check_winner():
    for (a, b, c) in wins:
        if board[a] == board[b] == board[c] != "":
            for i in (a, b, c):
                buttons[i].config(bg=colors["win"])
            messagebox.showinfo("Game Over", f" {board[a]} wins!")
            disable_buttons()
            return True
    if "" not in board:
        messagebox.showinfo("Draw", " It's a tie!")
        return True
    return False

def disable_buttons():
    for btn in buttons:
        btn.config(state="disabled")

def computer_move():
    empty_indices = [i for i in range(9) if board[i] == ""]
    if empty_indices:
        move = random.choice(empty_indices)
        board[move] = computer
        buttons[move].config(text=computer, fg=colors[computer])
        if not check_winner():
            pass

def click(index):
    if board[index] == "":
        board[index] = player
        buttons[index].config(text=player, fg=colors[player])
        if not check_winner():
            root.after(400, computer_move)  # Delay for computer move

def reset():
    global board
    board = [""] * 9
    for btn in buttons:
        btn.config(text="", bg=colors["bg"], state="normal")

# --- UI Setup ---
frame = tk.Frame(root, bg="#1A1A1A")
frame.pack(pady=20)

for i in range(9):
    btn = tk.Button(frame, text="", font=("Arial", 24, "bold"),
                    width=5, height=2, bg=colors["bg"],
                    activebackground=colors["hover"],
                    command=lambda i=i: click(i))
    btn.grid(row=i//3, column=i%3, padx=5, pady=5)
    buttons.append(btn)

# Reset Button
reset_btn = tk.Button(root, text=" Reset Game", font=("Arial", 14, "bold"),
                      bg="#6A5ACD", fg="white", padx=10, pady=5, command=reset)
reset_btn.pack(pady=10)

root.mainloop()

