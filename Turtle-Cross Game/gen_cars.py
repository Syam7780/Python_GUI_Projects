import random
from turtle import Turtle


class Cars:
    def __init__(self):
        self.colors = ["red", "orange", "teal", "green", "purple", "navy", "pink", "olive", "gold"]
        self.cars = []

    def genaratecar(self):
        c = random.randint(1, 6)
        if c == 1:
            car = Turtle(shape="square")
            car.up()
            car.speed(0)
            car.shapesize(stretch_wid=1, stretch_len=2)
            car.goto(x=300, y=random.randint(-250, 250))
            car.color(random.choice(self.colors))
            self.cars.append(car)

    def movecars(self):
        for car in self.cars:
            if car.xcor() < -330:
                self.cars.remove(car)
            car.back(10)

    def smash(self, p):
        for car in self.cars:
            if p.player.distance(car) < 25:
                return True
