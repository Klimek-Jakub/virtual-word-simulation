import tkinter as tk
from tkinter import ttk

from CyberSheep import CyberSheep
from Human import Human
from Wolf import Wolf
from Sheep import Sheep
from Fox import Fox
from Turtle import Turtle
from Antelope import Antelope

from Grass import Grass
from Belladona import Belladonna
from SosnowskyWeed import SosnowskyWeed
from Guarana import Guarana
from SowThistle import SowThistle

from Organism import Organism


class HexButton:
    def __init__(self, canvas, command=None, **kwargs):
        self.canvas = canvas
        self.text = kwargs.pop('text', '')
        self.bg_color = kwargs.pop('bg', 'white')
        self.fg_color = kwargs.pop('fg', 'black')
        self.command = command


        self.polygon_id = None
        self.text_id = None
        self.tag = f"hex_{id(self)}"

    def config(self, **kwargs):
        if 'text' in kwargs:
            self.text = kwargs.pop('text')
        if 'bg' in kwargs:
            self.bg_color = kwargs.pop('bg')
        if 'fg' in kwargs:
            self.fg_color = kwargs.pop('fg')


        if hasattr(self, 'last_coords'):
            self.draw(*self.last_coords)

    def draw(self, x, y, w, h):

        self.last_coords = (x, y, w, h)

        if self.polygon_id: self.canvas.delete(self.polygon_id)
        if self.text_id: self.canvas.delete(self.text_id)

        points = [
            x + w / 2, y,
            x + w, y + h / 4,
            x + w, y + h * 3 / 4,
            x + w / 2, y + h,
            x, y + h * 3 / 4,
            x, y + h / 4
        ]

        self.polygon_id = self.canvas.create_polygon(
            points, fill=self.bg_color, outline='black', width=1, tags=self.tag
        )

        if self.text:
            self.text_id = self.canvas.create_text(
                x + w / 2, y + h / 2, text=self.text, fill=self.fg_color,
                font=("Arial", max(8, int(h / 3)), "bold"), tags=self.tag
            )

        self.canvas.tag_bind(self.tag, "<Button-1>", lambda event: self._on_click())

    def _on_click(self):
        if self.command:
            self.command()


class GameWindow(tk.Tk):
    def __init__(self, world, w, h, which_type):
        super().__init__()
        self.Organism = None
        self.world = world
        self.width = w
        self.height = h
        self.w_type = which_type

        self.title("Simulations of the world")
        self.geometry("900x700")

        self.buttons = {}
        self.board = None
        self.logs = None

        self.initialize_components()
        self.setup_key_listener()

        self.world.addOrganism(Human(self.world, 0, 2, 2))
        self.world.addOrganism(Wolf(self.world, 4, 2))
        self.world.addOrganism(Wolf(self.world, 14, 2))
        self.world.addOrganism(Sheep(self.world, 2, 6))
        self.world.addOrganism(Sheep(self.world, 12, 6))
        self.world.addOrganism(Fox(self.world, 6, 8))
        self.world.addOrganism(Fox(self.world, 16, 8))
        self.world.addOrganism(Turtle(self.world, 2, 12))
        self.world.addOrganism(Turtle(self.world, 12, 12))
        self.world.addOrganism(Antelope(self.world, 4, 14))
        self.world.addOrganism(Antelope(self.world, 14, 14))
        self.world.addOrganism(CyberSheep(self.world, 8, 4))
        self.world.addOrganism(CyberSheep(self.world, 18, 4))
        self.world.addOrganism(Grass(self.world, 1, 1))
        self.world.addOrganism(Grass(self.world, 10, 1))
        self.world.addOrganism(Belladonna(self.world, 5, 5))
        self.world.addOrganism(Belladonna(self.world, 15, 5))
        self.world.addOrganism(SosnowskyWeed(self.world, 9, 9))
        self.world.addOrganism(SosnowskyWeed(self.world, 19, 9))
        self.world.addOrganism(Guarana(self.world, 3, 11))
        self.world.addOrganism(Guarana(self.world, 13, 11))
        self.world.addOrganism(SowThistle(self.world, 7, 13))
        self.world.addOrganism(SowThistle(self.world, 17, 13))

        self.draw_board()

    def initialize_components(self):
        if self.w_type:

            self.board = tk.Canvas(self, bg="darkgray", highlightthickness=0)
            self.board.pack(side="left", fill="both", expand=True)
            self.hex_grid()
        else:
            self.board = tk.Frame(self)
            self.board.pack(side="left", fill="both", expand=True)
            self.two_d_grid()

        self.side_and_log_area()

    def two_d_grid(self):
        for i in range(self.height):
            self.board.grid_rowconfigure(i, weight=1)
        for j in range(self.width):
            self.board.grid_columnconfigure(j, weight=1)

        for i in range(self.height * self.width):
            x = i % self.width
            y = i // self.width

            btn = tk.Label(self.board, text="", bg="white", relief="solid", borderwidth=1)
            btn.bind("<Button-1>", lambda event, cx=x, cy=y: self.on_place_click(cx, cy))
            btn.grid(row=y, column=x, sticky="nsew")
            self.buttons[(x, y)] = btn

    def hex_grid(self):
        for y in range(self.height):
            for x in range(self.width):
                btn = HexButton(
                    self.board,
                    text="",
                    command=lambda cx=x, cy=y: self.on_place_click(cx, cy)
                )
                self.buttons[(x, y)] = btn

        self.board.bind("<Configure>", self.component_resized)

    def component_resized(self, event):
        panel_width = event.width
        panel_height = event.height
        if panel_width == 0 or panel_height == 0:
            return

        dynamic_change_in_weight = panel_width / (self.width + 0.5)
        dynamic_height = panel_height / (self.height * 0.75 + 0.25)

        for y in range(self.height):
            for x in range(self.width):
                btn = self.buttons[(x, y)]
                pixel_x = x * dynamic_change_in_weight
                if y % 2 != 0:
                    pixel_x += dynamic_change_in_weight / 2
                pixel_y = y * dynamic_height * 0.75

                btn.draw(pixel_x, pixel_y, dynamic_change_in_weight, dynamic_height)

    def on_place_click(self, x, y):

        clicked_organism = self.world.getOrganism(x, y)

        if clicked_organism is not None:
            species = clicked_organism.getSpecies()
            self.add_log(f"You clicked on {species} at [{x}, {y}]")
        else:
            if not self.w_type:
                self.add_log(f"This cell has been clicked: [{x}, {y}]")
            else:
                self.add_log(f"This hexagon has been clicked: [{x}, {y}]")

        self.handle_with_click(x, y)

    def side_and_log_area(self):
        side_panel = tk.Frame(self, width=300)
        side_panel.pack(side="right", fill="y")
        side_panel.pack_propagate(False)

        button_panel = tk.Frame(side_panel)
        button_panel.pack(side="bottom", fill="x")

        next_round_button = tk.Button(
            side_panel, text="Next turn", height=2, takefocus=False, command=self.next_turn_action
        )
        next_round_button.pack(side="top", fill="x")

        save_button = tk.Button(
            button_panel, text="Save a Game", takefocus=False, command=self.save_game_action
        )
        save_button.pack(side="top", fill="x")

        load_button = tk.Button(
            button_panel, text="Load Game", takefocus=False, command=self.load_game_action
        )
        load_button.pack(side="top", fill="x")

        self.logs = tk.Text(side_panel, state="disabled")
        scroll_pane = tk.Scrollbar(side_panel, command=self.logs.yview)
        self.logs.configure(yscrollcommand=scroll_pane.set)

        scroll_pane.pack(side="right", fill="y")
        self.logs.pack(side="left", fill="both", expand=True)

    def next_turn_action(self):
        human = self.world.getHuman()
        if human is not None:
            human.setDirection(-1)
        self.world.makeTurn()
        self.add_log("Next round has been started")
        self.draw_board()

    def save_game_action(self):
        if not self.world.isHex():
            self.world.saveGame("save.dat")
        else:
            self.world.saveGame("saveSquare.dat")
        self.add_log("Game has been saved")
        self.logs_from_world()

    def load_game_action(self):
        if not self.world.isHex():
            load_world = self.world.__class__.loadGame("save.dat")
        else:
            load_world = self.world.__class__.loadGame("saveSquare.dat")

        if load_world is not None:
            self.world = load_world
            self.logs_from_world()
            self.add_log("Game has been loaded")
            self.draw_board()
        else:
            self.add_log("It is not possible to load")

    def setup_key_listener(self):
        self.bind("<Key>", self.key_pressed)
        self.focus_set()

    def key_pressed(self, event):
        human = self.world.getHuman()
        keysym = event.keysym.upper()

        if human is not None:
            if keysym == 'R':
                human.isActive()
                if 0 < human.getCooldown() < 5:
                    self.add_log("You cannot use it right now")
                self.world.makeTurn()
                self.draw_board()
                self.logs_from_world()
                return

            if not self.w_type:
                if keysym == 'W':
                    human.setDirection(0)
                elif keysym == 'D':
                    human.setDirection(1)
                elif keysym == 'S':
                    human.setDirection(2)
                elif keysym == 'A':
                    human.setDirection(3)
            else:
                if keysym == 'Q':
                    human.setDirection(0)
                elif keysym == 'W':
                    human.setDirection(1)
                elif keysym == 'S':
                    human.setDirection(2)
                elif keysym == 'X':
                    human.setDirection(3)
                elif keysym == 'Z':
                    human.setDirection(4)
                elif keysym == 'A':
                    human.setDirection(5)

            if human.getDirection() != -1:
                self.world.makeTurn()
                self.logs_from_world()
                self.add_log("Human moved.")
                self.draw_board()
                return

        if keysym == 'N':
            if human is not None:
                human.setDirection(-1)
            self.world.makeTurn()
            self.logs_from_world()
            self.add_log("--- New turn has been started ---")
            self.draw_board()

        if keysym == 'I':
            self.add_log("Jakub Klimek s208274")

    def logs_from_world(self):
        words = self.world.getLogs()
        if words:
            for msg in words:
                self.add_log(msg)
        self.world.clearMessage()

    def add_log(self, message):
        self.logs.config(state="normal")
        self.logs.insert("end", message + "\n")
        self.logs.see("end")
        self.logs.config(state="disabled")

    def handle_with_click(self, x, y):
        if self.world.getOrganism(x, y) is not None:
            self.add_log("This place is occupied")
        else:
            options = ["Human", "Wolf", "Sheep", "Fox", "Turtle", "Antelope", "CyberSheep", "Grass",
                       "Belladonna", "SowThistle", "Sosnowsky", "Guarana"]

            dialog = tk.Toplevel(self)
            dialog.title("Spawner")
            dialog.geometry("250x120")
            dialog.transient(self)
            dialog.grab_set()

            tk.Label(dialog, text="Choose Organism to spawn:").pack(pady=5)

            combo = ttk.Combobox(dialog, values=options, state="readonly")
            combo.set(options[1])
            combo.pack(pady=5)

            choice_var = tk.StringVar()

            def on_confirm():
                choice_var.set(combo.get())
                dialog.destroy()

            tk.Button(dialog, text="OK", command=on_confirm).pack(pady=5)
            self.wait_window(dialog)

            choice = choice_var.get()
            if choice:
                if choice == "Human":
                    if self.world.getHuman() is not None:
                        self.add_log("Human already existed")
                        return
                    else:
                        self.world.addOrganism(Human(self.world, 0, x, y))
                elif choice == "Wolf":
                    self.world.addOrganism(Wolf(self.world, x, y))
                elif choice == "Sheep":
                    self.world.addOrganism(Sheep(self.world, x, y))
                elif choice == "Fox":
                    self.world.addOrganism(Fox(self.world, x, y))
                elif choice == "Turtle":
                    self.world.addOrganism(Turtle(self.world, x, y))
                elif choice == "Antelope":
                    self.world.addOrganism(Antelope(self.world, x, y))
                elif choice == "Grass":
                    self.world.addOrganism(Grass(self.world, x, y))
                elif choice == "Belladonna":
                    self.world.addOrganism(Belladonna(self.world, x, y))
                elif choice == "Sosnowsky":
                    self.world.addOrganism(SosnowskyWeed(self.world, x, y))
                elif choice == "Guarana":
                    self.world.addOrganism(Guarana(self.world, x, y))
                elif choice == "SowThistle":
                    self.world.addOrganism(SowThistle(self.world, x, y))
                elif choice == "CyberSheep":
                    self.world.addOrganism(CyberSheep(self.world, x, y))

                self.add_log(choice + " is a new player on a board")
                self.draw_board()

    def draw_board(self):
        for coords, button in self.buttons.items():
            button.config(text="", bg="white")

        for org in self.world.organisms:
            if org is None:
                continue

            x = org.x
            y = org.y

            if (x, y) in self.buttons:
                button = self.buttons[(x, y)]
                species = org.getSpecies()
                button.config(text=species[0], fg="black")

                bg_color = "darkgray"
                fg_color = "black"

                if species == "Human":
                    bg_color = "black"
                    fg_color = "white"
                elif species == "Antelope":
                    bg_color = "pink"
                elif species == "Wolf":
                    bg_color = "red"
                elif species == "Sheep":
                    bg_color = "lightgray"
                elif species == "Turtle":
                    bg_color = "blue"
                elif species == "Belladonna":
                    bg_color = "magenta"
                elif species == "Grass":
                    bg_color = "green"
                elif species == "SowThistle":
                    bg_color = "yellow"
                elif species == "Guarana":
                    bg_color = "orange"
                elif species == "SosnowskyWeed":
                    bg_color = "cyan"
                elif species == "CyberSheep":
                    bg_color = "gold"

                button.config(bg=bg_color, fg=fg_color)

        self.board.update_idletasks()