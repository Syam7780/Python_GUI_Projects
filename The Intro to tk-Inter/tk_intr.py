import tkinter

window = tkinter.Tk()
window.minsize(width=500, height=600)
window.title("This is a tkinter Window")
label = tkinter.Label(text="Iam a Label")
label.grid(column=0, row=0)


def activate_btn():
    txt = inp.get()
    label["text"] = txt


inp = tkinter.Entry()
inp.config(width=30)
inp.grid(column=1, row=1)

btn = tkinter.Button(text="Click Me", command=activate_btn)
btn.grid(column=2, row=0)
btn.config(bg="orange", fg="white")


text = tkinter.Text(height=5, width=30)
text.focus()
text.grid(column=3, row=3)

spin = tkinter.Spinbox()
spin.config(from_=0, to=10, width=10)
spin.grid(column=4, row=0)

a = tkinter.IntVar()
check = tkinter.Checkbutton(text="option 1", variable=a)
check.grid(column=5, row=5)


def get_value():
    print(b.get())


b = tkinter.StringVar()
radio = tkinter.Radiobutton(text="Radio", variable=b, value="hai", command=get_value)
radio1 = tkinter.Radiobutton(text="Radio1", variable=b, value="hello")
radio.grid(column=6, row=0)
radio1.grid(column=6, row=1)

lst = tkinter.Listbox(height=3)
l = ["apple", "banana", "Mango", ]
for item in l:
    lst.insert(l.index(item), item)
lst.grid(column=7, row=7)
window.mainloop()