import tkinter as tk
from tkinter import messagebox
import random

# ---------------- GAME DATA ----------------

symbols = [
    "🍎", "🍎",
    "🍌", "🍌",
    "🍇", "🍇",
    "🍊", "🍊",
    "🍉", "🍉",
    "🥝", "🥝",
    "🍓", "🍓",
    "🥭", "🥭"
]

buttons = []
first_card = None
second_card = None
moves = 0
matched = 0


# ---------------- NEW GAME ----------------

def new_game():
    global first_card, second_card, moves, matched

    random.shuffle(symbols)

    first_card = None
    second_card = None
    moves = 0
    matched = 0

    move_label.config(text="Moves: 0")
    result_label.config(text="Find all matching pairs!")

    for button in buttons:
        button.config(text="?", state="normal")


# ---------------- CHECK MATCH ----------------

def check_match():
    global first_card, second_card, moves, matched

    moves += 1
    move_label.config(text=f"Moves: {moves}")

    if symbols[first_card] == symbols[second_card]:

        buttons[first_card].config(state="disabled")
        buttons[second_card].config(state="disabled")

        matched += 2

        first_card = None
        second_card = None

        if matched == 16:
            game_completed()

    else:
        root.after(700, hide_cards)


# ---------------- HIDE CARDS ----------------

def hide_cards():
    global first_card, second_card

    buttons[first_card].config(text="?")
    buttons[second_card].config(text="?")

    first_card = None
    second_card = None


# ---------------- CARD CLICK ----------------

def card_clicked(index):
    global first_card, second_card

    if buttons[index]["state"] == "disabled":
        return

    if first_card == index:
        return

    if first_card is None:

        first_card = index
        buttons[index].config(text=symbols[index])

    elif second_card is None:

        second_card = index
        buttons[index].config(text=symbols[index])

        root.after(300, check_match)


# ---------------- GAME COMPLETED ----------------

def game_completed():

    result_label.config(text="GAME COMPLETED!")

    messagebox.showinfo(
        "Congratulations!",
        f"Congratulations!\n\n"
        f"You completed the Memory Card Game!\n\n"
        f"Number of moves: {moves}"
    )

    answer = messagebox.askyesno(
        "Play Again?",
        "Would you like to start a new game?"
    )

    if answer:
        new_game()
    else:
        root.destroy()


# ---------------- MAIN WINDOW ----------------

root = tk.Tk()

root.title("Memory Card Matching Game")
root.geometry("560x650")
root.resizable(False, False)

root.configure(bg="#E8F0FE")


# ---------------- TITLE ----------------

title_label = tk.Label(
    root,
    text="MEMORY CARD GAME",
    font=("Arial", 24, "bold"),
    bg="#E8F0FE"
)

title_label.pack(pady=15)


# ---------------- INSTRUCTIONS ----------------

instruction_label = tk.Label(
    root,
    text="Find all matching pairs!",
    font=("Arial", 14),
    bg="#E8F0FE"
)

instruction_label.pack()


# ---------------- MOVE COUNTER ----------------

move_label = tk.Label(
    root,
    text="Moves: 0",
    font=("Arial", 15, "bold"),
    bg="#E8F0FE"
)

move_label.pack(pady=8)


# ---------------- GAME BOARD ----------------

frame = tk.Frame(
    root,
    bg="#E8F0FE"
)

frame.pack(pady=15)


for i in range(16):

    button = tk.Button(
        frame,
        text="?",
        font=("Arial", 20, "bold"),
        width=5,
        height=2,
        command=lambda i=i: card_clicked(i)
    )

    button.grid(
        row=i // 4,
        column=i % 4,
        padx=6,
        pady=6
    )

    buttons.append(button)


# ---------------- RESULT MESSAGE ----------------

result_label = tk.Label(
    root,
    text="Good luck!",
    font=("Arial", 15, "bold"),
    bg="#E8F0FE"
)

result_label.pack(pady=10)


# ---------------- NEW GAME BUTTON ----------------

restart_button = tk.Button(
    root,
    text="New Game",
    font=("Arial", 13, "bold"),
    command=new_game,
    width=15
)

restart_button.pack(pady=8)


# ---------------- EXIT BUTTON ----------------

exit_button = tk.Button(
    root,
    text="Exit",
    font=("Arial", 13, "bold"),
    command=root.destroy,
    width=15
)

exit_button.pack(pady=5)


# ---------------- START GAME ----------------

new_game()

root.mainloop()