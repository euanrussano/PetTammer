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

        # -----------------------
        # Window configuration
        # -----------------------
        self.title("Pet Taming Adventure")
        self.geometry("1100x700")
        self.resizable(False, False)

        # Create the main layout
        self.create_main_layout()

    # ==================================================
    # MAIN LAYOUT
    # ==================================================
    def create_main_layout(self):
        """
        Creates the main layout of the window using Frames.
        """

        main_frame = ttk.Frame(self, padding=10)
        main_frame.pack(fill="both", expand=True)

        # Configure grid layout
        main_frame.columnconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=2)
        main_frame.columnconfigure(2, weight=1)

        main_frame.rowconfigure(0, weight=1)
        main_frame.rowconfigure(1, weight=1)

        self.create_player_info(main_frame)
        self.create_location_and_pet(main_frame)
        self.create_inventory_and_quests(main_frame)
        self.create_diary(main_frame)
        self.create_actions(main_frame)

    # ==================================================
    # PLAYER INFO
    # ==================================================
    def create_player_info(self, parent):
        frame = ttk.LabelFrame(parent, text="Player Info")
        frame.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)

        ttk.Label(frame, text="Name: Alex").pack(anchor="w", pady=2)
        ttk.Label(frame, text="Gold: 120").pack(anchor="w", pady=2)
        ttk.Label(frame, text="Level: 3").pack(anchor="w", pady=2)
        ttk.Label(frame, text="XP: 80 / 150").pack(anchor="w", pady=2)

    # ==================================================
    # LOCATION + PET
    # ==================================================
    def create_location_and_pet(self, parent):
        frame = ttk.Frame(parent)
        frame.grid(row=0, column=1, sticky="nsew")

        # -------- Location --------
        location_frame = ttk.LabelFrame(frame, text="Current Location")
        location_frame.pack(fill="x", padx=5, pady=5)

        ttk.Label(location_frame, text="Forest Clearing", font=("Arial", 12, "bold")).pack(anchor="w")

        # tk.Label is used here because it supports width and height
        tk.Label(
            location_frame,
            text="[ Location Image ]",
            relief="sunken",
            width=40,
            height=5
        ).pack(pady=5)

        # -------- Pet --------
        pet_frame = ttk.LabelFrame(frame, text="Wild Pet")
        pet_frame.pack(fill="x", padx=5, pady=5)

        ttk.Label(pet_frame, text="Name: Ember Fox").pack(anchor="w")
        ttk.Label(pet_frame, text="HP: 45 / 60").pack(anchor="w")
        ttk.Label(pet_frame, text="Resistance: Medium").pack(anchor="w")

        tk.Label(
            pet_frame,
            text="[ Pet Image ]",
            relief="sunken",
            width=40,
            height=5
        ).pack(pady=5)

    # ==================================================
    # INVENTORY + QUESTS
    # ==================================================
    def create_inventory_and_quests(self, parent):
        frame = ttk.Frame(parent)
        frame.grid(row=0, column=2, sticky="nsew")

        # -------- Inventory --------
        inventory_frame = ttk.LabelFrame(frame, text="Inventory")
        inventory_frame.pack(fill="both", expand=True, padx=5, pady=5)

        self.inventory_list = tk.Listbox(inventory_frame, height=8)
        self.inventory_list.pack(fill="both", expand=True)

        self.inventory_list.insert("end", "Basic Net")
        self.inventory_list.insert("end", "Soothing Treat")
        self.inventory_list.insert("end", "Old Whistle")

        # -------- Quests --------
        quest_frame = ttk.LabelFrame(frame, text="Quests")
        quest_frame.pack(fill="both", expand=True, padx=5, pady=5)

        self.quest_list = tk.Listbox(quest_frame, height=6)
        self.quest_list.pack(fill="both", expand=True)

        self.quest_list.insert("end", "✔ Calm a Forest Pet")
        self.quest_list.insert("end", "⬜ Find Rare Treat")

    # ==================================================
    # DIARY / LOG
    # ==================================================
    def create_diary(self, parent):
        frame = ttk.LabelFrame(parent, text="Diary")
        frame.grid(row=1, column=0, columnspan=2, sticky="nsew", padx=5, pady=5)

        self.diary_text = tk.Text(frame, height=8, state="disabled", wrap="word")
        self.diary_text.pack(fill="both", expand=True)

        self.log_message("You arrived at the Forest Clearing.")
        self.log_message("A wild Ember Fox appears.")

    def log_message(self, message):
        self.diary_text.config(state="normal")
        self.diary_text.insert("end", f"- {message}\n")
        self.diary_text.config(state="disabled")
        self.diary_text.see("end")

    # ==================================================
    # ACTIONS (MOVEMENT + TOOLS)
    # ==================================================
    def create_actions(self, parent):
        frame = ttk.LabelFrame(parent, text="Actions")
        frame.grid(row=1, column=2, sticky="nsew", padx=5, pady=5)

        # -------- Movement --------
        movement_frame = ttk.Frame(frame)
        movement_frame.pack(pady=10)

        ttk.Button(movement_frame, text="North").grid(row=0, column=1)
        ttk.Button(movement_frame, text="West").grid(row=1, column=0)
        ttk.Button(movement_frame, text="East").grid(row=1, column=2)
        ttk.Button(movement_frame, text="South").grid(row=2, column=1)

        # -------- Tools --------
        ttk.Label(frame, text="Equipped Tool:").pack(anchor="w", pady=(10, 0))

        self.tool_var = tk.StringVar(value="Basic Net")
        tool_box = ttk.Combobox(
            frame,
            textvariable=self.tool_var,
            values=["Basic Net", "Soothing Treat", "Advanced Harness"]
        )
        tool_box.pack(fill="x", pady=5)

        ttk.Button(frame, text="Use Tool").pack(fill="x")


# ==================================================
# PROGRAM ENTRY POINT
# ==================================================
if __name__ == "__main__":
    app = PetTamingGameUI()
    app.mainloop()
