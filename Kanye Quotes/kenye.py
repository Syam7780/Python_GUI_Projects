import requests
import tkinter


def quote():
    response = requests.get("https://api.kanye.rest/")
    response.raise_for_status()
    data = response.json()
    print(data["quote"])
    canvas.itemconfig(txt, text=data["quote"])


window = tkinter.Tk()
window.minsize(width=400, height=650)
window.config(padx=50, pady=50, bg="pink")
canvas = tkinter.Canvas(width=300, height=414, bg="pink", highlightthickness=0)
image = tkinter.PhotoImage(file="./background.png")
canvas.create_image(150, 207, image=image)
canvas.grid(column=1, row=1)

txt = canvas.create_text(150, 150, text="KANYE QUOTES HERE!", fill="white", width=250, font=("arial", 20, 'bold'))

emoji = tkinter.PhotoImage(file="./kanye.png",)
btn = tkinter.Button(image=emoji, highlightthickness=0, command=quote, bg="pink")
btn.grid(column=1, row=2)
window.mainloop()
