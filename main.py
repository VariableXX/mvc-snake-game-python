import tkinter as tk
from model import SnakeGameModel
from view import SnakeGameView
from controller import SnakeGameController

def main():
    root = tk.Tk()
    root.title("MVC Snake Game")

    # Game configuration
    width = 20
    height = 20
    cell_size = 20

    model = SnakeGameModel(width, height)
    view = SnakeGameView(root, width, height, cell_size)
    controller = SnakeGameController(model, view)

    # Start the game
    controller.run_game_loop()
    
    root.mainloop()

if __name__ == "__main__":
    main()
