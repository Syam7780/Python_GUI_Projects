import tkinter
import math

rep = 1
call = ""

window = tkinter.Tk()
window.title("pomodoro")
window.minsize(height=500, width=600)
window.config(bg="teal", padx=175, pady=50)

canvas = tkinter.Canvas(height=250, width=250, bg="teal", highlightthickness=0)
canvas.grid(column=1, row=1)
photo = tkinter.PhotoImage(file="tomato.png")
canvas.create_image(125, 125, image=photo)

time = canvas.create_text(125, 150, text="00:00", fill="white", font=("courier", 35, "bold"))


label = tkinter.Label(bg="teal", fg="cyan")
label.config(text="Timer", font=("courier", 35, "bold"))
label.grid(column=1, row=0)


def stop():
    global call
    window.after_cancel(call)
    canvas.itemconfig(time, text="00:00")
    label.config(text="Timer", fg="cyan", font=("courier", 35, "bold"))
    mark["text"] = ""
    mark["bg"] = "teal"


def strt():
    global rep
    long = 25
    short = 5
    rest = 20
    if rep % 2 != 0:
        label.config(text="Work", fg="spring green")
        st(long*60)
    elif rep == 8:
        label.config(text="Break", fg="red")
        st(rest*60)
        mark["text"] += "✅"
        mark["bg"] = "green"
        rep = 0
    else:
        label.config(text="Break", fg="pink")
        st(short*60)


def st(count):
    global rep
    global call
    mn = math.floor(count / 60)
    sec = count % 60
    if sec < 10:
        sec = f"0{sec}"
    if count > 0:
        canvas.itemconfig(time, text=f"{mn}:{sec}")
        call = window.after(1000, st, count-1)
    else:
        rep += 1
        strt()


start = tkinter.Button(text="Start", bg="orange", fg="white", width=7, highlightthickness=0, command=strt)
start.grid(column=0, row=2)

reset = tkinter.Button(text="Reset", bg="orange", fg="white", width=7, highlightthickness=0, command=stop)
reset.grid(column=2, row=2)

mark = tkinter.Label(fg="white", bg="teal")
mark.grid(column=1, row=2)
window.mainloop()
