import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Maru-Batsu")
root.configure(bg="#F8F6FF")

player = "X"
board = [""] * 9

def check_winner():
    win_combos = [
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6)
    ]
    for a,b,c in win_combos:
        if board[a] == board[b] == board[c] and board[a] != "":
            buttons[a].config(bg="#FFD6A5")
            buttons[b].config(bg="#FFD6A5")
            buttons[c].config(bg="#FFD6A5")
            return board[a]
    if "" not in board:
        return "Draw"
    return None

def click(pos):
    global player
    if board[pos] == "":
        board[pos] = player
        buttons[pos]["text"] = player
        
        if player == "X":
            buttons[pos].config(fg="#B76E79")
        else:
            buttons[pos].config(fg="#5F9EA0")

        winner = check_winner()
        if winner:
            if winner == "Draw":
                messagebox.showinfo("Game Over", "It's a Draw!")
            else:
                messagebox.showinfo("Game Over", f"{winner} Wins!")
            reset()
        else:
            player = "O" if player == "X" else "X"

def reset():
    global board, player
    board = [""] * 9
    player = "X"
    for b in buttons:
        b.config(text="", bg="#E6E6FA", fg="black")

buttons = []

for i in range(9):
    btn = tk.Button(
        root, text="", font=("Comic Sans MS", 28, "bold"), width=5, height=2, bg="#E6E6FA", command=lambda i=i: click(i)
    )
    btn.grid(row=i//3, column=i%3, padx=3, pady=3)
    buttons.append(btn)

reset_btn = tk.Button(
    root, text="Reset", font=("Verdana", 14, "bold"), bg="#CDE7BE", command=reset
)
reset_btn.grid(row=3, column=0, columnspan=3, sticky="we", pady=5)

root.mainloop()