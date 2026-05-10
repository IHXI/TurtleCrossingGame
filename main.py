import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

player = Player()
score = Scoreboard()
car_manager = CarManager()
screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)
screen.listen()
screen.onkeypress(player.move, "Up")

game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()
    car_manager.create_cars()
    car_manager.move_cars()

    if player.pos() == (0, 280):
        score.level_update()
        player.reset_position()
        car_manager.level_up()

    for car in car_manager.all_cars[0:]:
        if player.distance(car) < 25:
            score.end_game()
            game_is_on = False



screen.exitonclick()