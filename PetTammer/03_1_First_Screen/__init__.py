import tkinter as tk
from tkinter import ttk


class PetTamingGameUI(tk.Tk):
    """
    Main window of the Pet Taming game.
    This class is ONLY responsible for the user interface.
    Game logic will be added later.
    """

    def __init__(self):
        super().__init__()
        self.__gold = 120

        # -----------------------
        # Window configuration
        # -----------------------
        self.title("Pet Taming Adventure")

        self.create_player_info(self)

    @property
    def gold(self):
        return self.__gold

    @gold.setter
    def gold(self, gold):
        self.__gold = gold
        self.gold_label.config(text=f"Gold: {self.gold}")


    # ==================================================
    # PLAYER INFO
    # ==================================================
    def create_player_info(self, parent):
        frame = ttk.LabelFrame(parent, text="Player Info")
        frame.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)

        self.name_label = ttk.Label(frame, text="Name: Alex")
        self.name_label.pack(anchor="w", pady=2)
        self.gold_label = ttk.Label(frame, text="Gold: 120")
        self.gold_label.pack(anchor="w", pady=2)
        self.level_label = ttk.Label(frame, text="Level: 3")
        self.level_label.pack(anchor="w", pady=2)
        self.xp_level = ttk.Label(frame, text="XP: 80 / 150")
        self.xp_level.pack(anchor="w", pady=2)

        self.add_gold_button = ttk.Button(frame, text="+ Gold", command=self.add_gold)
        self.add_gold_button.pack(anchor="w", pady=2)

    def add_gold(self):
        self.gold += 10


# ==================================================
# PROGRAM ENTRY POINT
# ==================================================
if __name__ == "__main__":
    app = PetTamingGameUI()
    app.mainloop()