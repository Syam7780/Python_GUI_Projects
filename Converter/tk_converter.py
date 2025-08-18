import tkinter

window = tkinter.Tk()
window.minsize(width=400, height=500)
window.config(padx=100, pady=50)
inp = tkinter.Entry()
inp.config(width=20, border=3)
inp.grid(column=3, row=0)


lab = tkinter.Label (text="Miles")
lab.grid(column=4, row=0)

lab1 = tkinter.Label(text="equal to")
lab1.grid(column=2, row=1)

lab2 = tkinter.Label(text="")
lab2.grid(column=3, row=1)

lab3 = tkinter.Label(text="Km")
lab3.grid(column=4, row=1)


def calculate():
    km = inp.get()
    km = float(km) * 1.66
    lab2["text"] = round(km, 5)


btn = tkinter.Button(text="Calculate", command=calculate)
btn.grid(column=3, row=3)

window.mainloop()