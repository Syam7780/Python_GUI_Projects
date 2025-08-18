import tkinter
import pandas as pd
import random
try:
    data = pd.read_csv("./learn.csv")
    data = data.to_dict(orient="records")
except FileNotFoundError:
    data = pd.read_csv("./french_words.csv")
    data = data.to_dict(orient="records")

key = {}
new_dit = {}
cunt = " "


def remove(k):
    data.remove(k)
    new_data = pd.DataFrame(data)
    new_data.to_csv("./learn.csv")

def flip():
    canvas.create_image(400, 263, image=back_image)
    canvas.create_text(400, 50, text="English", fill="black", font=("arial", 25, "bold"))
    canvas.create_text(400, 200, text=f"{key["English"]}", fill="black", font=("arial", 25, "bold"))


def wrong():
    generate()
    global cunt
    window.after_cancel(cunt)
    canvas.create_image(400, 263, image=front_image)
    canvas.create_text(400, 50, text="French", fill="black", font=("arial", 25, "bold"))
    canvas.create_text(400, 200, text=f"{key["French"]}", fill="black", font=("arial", 25, "bold"))
    cunt = window.after(3000, flip)


def generate():
    global key
    key = random.choice(data)


def correct():
    global cunt
    generate()
    window.after_cancel(cunt)
    canvas.create_image(400, 263, image=front_image)
    canvas.create_text(400, 50, text="French", fill="black", font=("arial", 25, "bold"))
    canvas.create_text(400, 200, text=f"{key["French"]}", fill="black", font=("arial", 25, "bold"))
    cunt = window.after(3000, flip)
    remove(key)


window = tkinter.Tk()
window.minsize(width=900, height=700)
window.config(bg="#B1DDC6", pady=50, padx=100)

canvas = tkinter.Canvas(width=800, height=526, highlightthickness=0, bg="#B1DDC6")
canvas.grid(column=1, row=1)
canvas.grid(column=1, row=1, columnspan=2)
front_image = tkinter.PhotoImage(file="./card_front.png")
back_image = tkinter.PhotoImage(file="./card_back.png")
canvas.create_image(400, 263, image=front_image)

cross_image = tkinter.PhotoImage(file="./wrong.png")
tick_image = tkinter.PhotoImage(file="./right.png")

right_btn = tkinter.Button(image=tick_image, command=correct)
right_btn.grid(column=1, row=2)

wrong_btn = tkinter.Button(image=cross_image, command=wrong)
wrong_btn.grid(column=2, row=2)

correct()

window.mainloop()

