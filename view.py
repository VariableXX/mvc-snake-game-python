import tkinter as tk

class SnakeGameView:
    def __init__(self, root, width, height, cell_size=20):
        self.root = root
        self.cell_size = cell_size
        self.canvas = tk.Canvas(root, width=width * cell_size, height=height * cell_size, bg="black")
        self.canvas.pack()
        self.score_label = tk.Label(root, text="Score: 0", font=("Arial", 14))
        self.score_label.pack()

    def draw(self, model):
        self.canvas.delete("all")
        
        # Draw food
        fx, fy = model.food
        self.canvas.create_rectangle(
            fx * self.cell_size, fy * self.cell_size,
            (fx + 1) * self.cell_size, (fy + 1) * self.cell_size,
            fill="red"
        )

        # Draw snake
        for i, (x, y) in enumerate(model.snake):
            color = "green" if i == 0 else "lime green"
            self.canvas.create_rectangle(
                x * self.cell_size, y * self.cell_size,
                (x + 1) * self.cell_size, (y + 1) * self.cell_size,
                fill=color, outline="black"
            )

        self.score_label.config(text=f"Score: {model.score}")

        if model.game_over:
            self.canvas.create_text(
                self.canvas.winfo_width() / 2,
                self.canvas.winfo_height() / 2,
                text="GAME OVER\nPress 'R' to Restart",
                fill="white",
                font=("Arial", 20),
                justify="center"
            )
