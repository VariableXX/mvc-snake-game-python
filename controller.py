class SnakeGameController:
    def __init__(self, model, view):
        self.model = model
        self.view = view
        self.speed = 150  # milliseconds

        # Bind keys
        self.view.root.bind("<Up>", lambda e: self.model.set_direction((0, -1)))
        self.view.root.bind("<Down>", lambda e: self.model.set_direction((0, 1)))
        self.view.root.bind("<Left>", lambda e: self.model.set_direction((-1, 0)))
        self.view.root.bind("<Right>", lambda e: self.model.set_direction((1, 0)))
        self.view.root.bind("<r>", lambda e: self.restart_game())
        self.view.root.bind("<R>", lambda e: self.restart_game())

    def restart_game(self):
        if self.model.game_over:
            self.model.reset()
            self.run_game_loop()

    def run_game_loop(self):
        if not self.model.game_over:
            self.model.update()
            self.view.draw(self.model)
            self.view.root.after(self.speed, self.run_game_loop)
        else:
            self.view.draw(self.model)
