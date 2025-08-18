import json
import tkinter
from tkinter import messagebox
import random
import pyperclip
window = tkinter.Tk()
window.minsize(width=600, height=500)
window.config(pady=100, padx=50, bg="black")
photo = tkinter.PhotoImage(file="logo.png")
canvas = tkinter.Canvas(height=200, width=250, bg="black", highlightthickness=0)
canvas.grid(column=1, row=1)
canvas.create_image(125, 100, image=photo)
psw = ""

def generate_psw():
    global psw
    psw = ""
    inp1.delete(first=0, last=16)
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o',
               'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
    digits = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '0']
    symbols = ['!', '@', '#', '$', '%', '^', '&', '*', '(', ')', '/', '?']
    p = [random.choice(letters) for i in range(7)]
    p += [random.choice(digits) for i in range(5)]
    p += [random.choice(symbols) for i in range(4)]
    random.shuffle(p)
    for i in p:
        psw += i
    inp1.insert(0, string=f"{psw}")
    pyperclip.copy(psw)


def add_psw():
    if inp.get() == "" or inp1.get() == "" or inp2.get() == "":
        messagebox.showinfo(message="Please do not leave any field Empty", title="Warning!")
    else:
        add.config(bg="green")
        p = inp1.get()
        e = inp2.get()
        w = inp.get()
        dt = {
            w: {
                "email": e,
                "password": p
            }
        }
        ok = messagebox.askokcancel(message=f"would you like to add?\nEmail: {e}\npassword: {p}", title="Confirm")
        if ok:
            inp1.delete(first=0, last=len(inp1.get()))
            inp2.delete(first=0, last=len(inp2.get()))
            inp.delete(first=0, last=len(inp.get()))
            inp.focus()
            add.config(bg="red")
            data = ""
            try:
                with open("./passwords.json", "r") as file:
                    data = json.load(file)
                    data.update(dt)
            except FileNotFoundError:
                with open("./passwords.json", "w") as file:
                    json.dump(dt, file, indent=4)
            else:
                with open("./passwords.json", "w") as file:
                    json.dump(data, file, indent=4)

            messagebox.showinfo(message="Added Successfully ️✔️", title="Done")
        else:
            add.config(bg="red")
            return


def search_dtls():
    try:
        with open("./passwords.json", "r") as file:
            data = json.load(file)
            email = data[inp.get()]["email"]
            password = data[inp.get()]["password"]
            messagebox.showinfo(message=f"email: {email}\npassword: {password}", title=inp.get())
    except FileNotFoundError:
        messagebox.showinfo(message="No Data File Found")
    except KeyError:
        messagebox.showinfo(message="Requested Details are not Exists.")


label = tkinter.Label(text="Website Name", fg="white", bg="black", font=("courier", 12, "normal"))
label.grid(column=0, row=4)

inp = tkinter.Entry()
inp.config(width=20)
inp.grid(column=1, row=4)

label2 = tkinter.Label(text="Email/Username", fg="white", bg="black", font=("courier", 12, "normal"))
label2.grid(column=0, row=5)

inp2 = tkinter.Entry()
inp2.config(width=20)
inp2.grid(column=1, row=5)

label1 = tkinter.Label(text="Password", fg="white", bg="black", font=("courier", 12, "normal"))
label1.grid(column=0, row=6)

inp1 = tkinter.Entry()
inp1.config(width=20)
inp1.grid(column=1, row=6)

btn = tkinter.Button(text="Generate Password", bg="red", fg="white", command=generate_psw)
btn.grid(column=2, row=6)

add = tkinter.Button(text="Add Details", bg="red", fg="white", command=add_psw)
add.grid(column=1, row=7)

search = tkinter.Button(text="Search", bg="purple", fg="white", highlightthickness=0, width=15, command=search_dtls)
search.grid(column=2, row=4)

window.mainloop()
