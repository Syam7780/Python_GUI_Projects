from turtle import Turtle


class Score:
    def __init__(self):
        self.score = Turtle()
        self.level = 0
        self.score.up()
        self.score.ht()
        self.levelup()

    def levelup(self):
        self.level += 1
        self.score.clear()
        self.score.goto(x=-250, y=260)
        self.score.write(arg=f"Level : {self.level}", align="center", font=("arial", 15, "bold"))

    def over(self):
        self.score.goto(x=0, y=0)
        self.score.write(arg="Game Over!", align="center", font=("arial", 25, "normal"))
