from turtle import Turtle


class Player:
    def __init__(self):
        self.player = Turtle(shape="turtle")
        self.setplayer()

    def setplayer(self):
        self.player.up()
        self.player.goto(0, -280)
        self.player.left(90)

    def move(self):
        if self.player.ycor() == 280:
            self.reset()
        self.player.fd(10)

    def reset(self):
        self.player.goto(0, -280)