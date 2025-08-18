import turtle
from turtle import Screen
from player import Player
from gen_cars import Cars
from car_score import Score
import time

p = Player()
turtle.tracer(0)
s = Screen()
car = Cars()
score = Score()
s.setup(width=600, height=600)
game_on = True
s.listen()
s.onkey(p.move, "Up")
t = 0.09
while game_on:

    time.sleep(t)
    turtle.update()

    car.genaratecar()
    car.movecars()

    if car.smash(p):
        game_on = False
        score.over()

    if p.player.ycor() >= 280:
        p.reset()
        score.levelup()
        t *= 0.10

s.exitonclick()
