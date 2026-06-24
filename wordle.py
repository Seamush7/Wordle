from tkinter import *
import random
from tkinter import messagebox

class WordleApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Wordle Game")
        self.words = ['apple', 'plane', 'soare', 'crane', 'flame']
        self.current_word = self.words[random.randint(0, len(self.words) - 1)]
        self.current_row = 0
        self.current_col = 0
        self.grid = [['' for x in range(5)] for x in range(6)]
        
        self.create_grid()
        
        self.root.bind("<Key>", self.handle_keypress)

    def create_grid(self):
        self.grid_frame = Frame(self.root)
        self.grid_frame.pack(pady=20)

        self.grid_labels = []
        for r in range(6):
            row_labels = []
            for c in range(5):
                label = Label(self.grid_frame, text='', width=4, height=2, borderwidth=2, relief='solid', font=('Helvetica', 18))
                label.grid(row=r, column=c, padx=5, pady=5)
                row_labels.append(label)
            self.grid_labels.append(row_labels)
        
    def handle_keypress(self, event):
        key = event.char.lower()
        
        if event.keysym == 'BackSpace':
            if self.current_col > 0:
                self.current_col -= 1
                self.grid[self.current_row][self.current_col] = ''
                self.grid_labels[self.current_row][self.current_col].config(text='')
            return
        
        if event.keysym == 'Return':
            if self.current_col == 5:
                self.check_word()
            else:
                print("Not enough letters")
            return
        
        if key.isalpha() and len(key) == 1:
            if self.current_col < 5:
                self.grid[self.current_row][self.current_col] = key
                self.grid_labels[self.current_row][self.current_col].config(text=key)
                self.current_col += 1


    def check_word(self):
        guess = ''.join(self.grid[self.current_row])
        with open('valid-wordle-words.txt', 'r') as f:
            valid_words = [line.strip() for line in f]
        if guess not in valid_words:
            messagebox.showerror("Wordle", "Not a valid word")
            return
        
        word = self.current_word
        yellow_cells = {}
        for i in range(5):
            letter = guess[i]
            label = self.grid_labels[self.current_row][i]
            if letter == self.current_word[i]:
                label.config(bg='green', fg='white')
                word = word.replace(letter, '', 1)
                if letter in yellow_cells:
                    self.grid_labels[self.current_row][yellow_cells[letter]].config(bg='grey', fg='white')
                    yellow_cells.pop(letter)
            elif letter in word:
                label.config(bg='yellow', fg='black')
                yellow_cells[letter] = i
                word = word.replace(letter, '', 1)
            else:
                label.config(bg='grey', fg='white')

        if guess == self.current_word:
            print("Congratulations! You've guessed the word!")
            messagebox.showinfo("Wordle", "Congratulations! You've guessed the word!")
        elif self.current_row == 5:
            print(f"Game Over! The word was: {self.current_word}")
            messagebox.showinfo("Wordle", f"Game Over! The word was: {self.current_word}")
        else:
            self.current_row += 1
            self.current_col = 0
        

if __name__ == "__main__":
    root = Tk()
    app = WordleApp(root)
    root.mainloop()
