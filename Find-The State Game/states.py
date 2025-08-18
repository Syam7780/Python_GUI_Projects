import pandas as pd
import turtle

t = turtle.Turtle()
t.ht()
t.up()

data = pd.read_csv("50_states.csv")
states = data.state.to_list()

screen = turtle.Screen()
image = "blank_states_img.gif"
screen.addshape(image)
turtle.Turtle(shape=image)
chances = 50
correct = 0
while chances >= 1:
    name = screen.textinput(title=f"{correct}/50 States Correct", prompt="Enter a State Name.").title()
    if name == "Exit":
        break
    if name in states:
        x = int(data[data.state == name].x)
        y = int(data[data.state == name].y)
        states.remove(name)
        t.goto(x, y)
        t.write(name, align="center", font=("arial", 8, "normal"))
        print(x)
        correct += 1
    chances -= 1

dit = {
    "missed_states": states
}
missed_states = pd.DataFrame(dit)
missed_states.to_csv("states_to_learn.csv")

turtle.mainloop()
