import tkinter as tk
from tkinter import messagebox
from World import World
from GameWindow import GameWindow

def main():
    root = tk.Tk()
    root.withdraw()

    choice = messagebox.askquestion("Simulation game", "Do you want to use a Hex world?", icon='question')
    is_hex = (choice == 'yes')


    world = World(20, 20, is_hex)
    app = GameWindow(world, 20, 20, is_hex)
    app.mainloop()

if __name__ == "__main__":
    main()