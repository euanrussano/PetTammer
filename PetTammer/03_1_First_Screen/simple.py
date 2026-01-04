import tkinter as tk
from tkinter import ttk

class PetTamingGameUI(tk.Tk):

    def __init__(self):
        super().__init__()
        self.title("Pet Taming Adventure")

if __name__ == "__main__":
    app = PetTamingGameUI()
    app.mainloop()