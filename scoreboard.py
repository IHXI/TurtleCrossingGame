from turtle import Turtle
from player import Player
FONT = ("Courier", 24, "normal")

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.score = 0
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.teleport(-230, 260)
        self.write(f"level:{self.score}", align="center", font= FONT)
        self.hideturtle()


    def level_update(self):
            self.score += 1
            self.update_scoreboard()

    def end_game(self):
        self.home()
        self.write(f"GAME OVER!", align="center", font=FONT)

