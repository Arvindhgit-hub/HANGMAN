import tkinter as tk
from tkinter import messagebox
import random

# ---------------------------
# Basic Hangman Game (Tkinter)
# ---------------------------

WORDS = ["python", "developer", "computer", "program", "science",
         "engineer", "keyboard", "internet", "hangman", "software"]

class HangmanApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Hangman Game")
        self.root.geometry("400x450")
        self.root.resizable(False, False)
        self.root.config(bg="#f7f7f7")

        self.word = random.choice(WORDS).upper()
        self.guessed = ["_" for _ in self.word]
        self.attempts = 6
        self.used_letters = set()

        # Title
        tk.Label(root, text="🎯 Hangman", font=("Arial", 20, "bold"), bg="#f7f7f7").pack(pady=10)

        # Display Word
        self.word_label = tk.Label(root, text=" ".join(self.guessed),
                                   font=("Courier", 24, "bold"), bg="#f7f7f7")
        self.word_label.pack(pady=20)

        # Attempts Left
        self.status_label = tk.Label(root, text=f"Attempts left: {self.attempts}",
                                     font=("Arial", 12), bg="#f7f7f7")
        self.status_label.pack(pady=5)

        # Used letters
        self.used_label = tk.Label(root, text="Used letters: ",
                                   font=("Arial", 11), bg="#f7f7f7", fg="#555")
        self.used_label.pack(pady=5)

        # Entry for guessing
        self.entry = tk.Entry(root, font=("Arial", 14), width=5, justify="center")
        self.entry.pack(pady=10)

        # Buttons
        tk.Button(root, text="Guess", command=self.guess, width=10,
                  bg="#4CAF50", fg="white").pack(pady=5)
        tk.Button(root, text="New Game", command=self.new_game, width=10,
                  bg="#2196F3", fg="white").pack(pady=5)

        # Hangman drawing area
        self.canvas = tk.Canvas(root, width=200, height=200, bg="#fff")
        self.canvas.pack(pady=10)
        self.draw_hangman()

    def guess(self):
        letter = self.entry.get().upper().strip()
        self.entry.delete(0, tk.END)

        if not letter or len(letter) != 1 or not letter.isalpha():
            messagebox.showwarning("Invalid", "Please enter a single letter.")
            return

        if letter in self.used_letters:
            messagebox.showinfo("Note", "You already used that letter.")
            return

        self.used_letters.add(letter)
        self.used_label.config(text="Used letters: " + " ".join(sorted(self.used_letters)))

        if letter in self.word:
            for i, ch in enumerate(self.word):
                if ch == letter:
                    self.guessed[i] = letter
        else:
            self.attempts -= 1

        self.update_display()

    def update_display(self):
        self.word_label.config(text=" ".join(self.guessed))
        self.status_label.config(text=f"Attempts left: {self.attempts}")
        self.draw_hangman()

        if "_" not in self.guessed:
            messagebox.showinfo("You Win!", f"Correct! The word was {self.word}")
            self.new_game()
        elif self.attempts == 0:
            messagebox.showinfo("Game Over", f"You lost! The word was {self.word}")
            self.new_game()

    def new_game(self):
        self.word = random.choice(WORDS).upper()
        self.guessed = ["_" for _ in self.word]
        self.attempts = 6
        self.used_letters.clear()
        self.word_label.config(text=" ".join(self.guessed))
        self.status_label.config(text=f"Attempts left: {self.attempts}")
        self.used_label.config(text="Used letters: ")
        self.canvas.delete("all")
        self.draw_hangman()

    def draw_hangman(self):
        self.canvas.delete("all")
        # Base structure
        self.canvas.create_line(20, 180, 180, 180, width=2)
        self.canvas.create_line(50, 180, 50, 20, width=2)
        self.canvas.create_line(50, 20, 120, 20, width=2)
        self.canvas.create_line(120, 20, 120, 40, width=2)
        # Draw according to attempts left
        if self.attempts <= 5:
            self.canvas.create_oval(105, 40, 135, 70, width=2)  # Head
        if self.attempts <= 4:
            self.canvas.create_line(120, 70, 120, 120, width=2)  # Body
        if self.attempts <= 3:
            self.canvas.create_line(120, 80, 100, 100, width=2)  # Left Arm
        if self.attempts <= 2:
            self.canvas.create_line(120, 80, 140, 100, width=2)  # Right Arm
        if self.attempts <= 1:
            self.canvas.create_line(120, 120, 100, 150, width=2)  # Left Leg
        if self.attempts <= 0:
            self.canvas.create_line(120, 120, 140, 150, width=2)  # Right Leg


# ---------------------------
# Run the App
# ---------------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = HangmanApp(root)
    root.mainloop()
