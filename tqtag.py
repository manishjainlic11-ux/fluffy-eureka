from tkinter import *
from tkinter import messagebox as mb

w = Tk()
w.title("Routine")

def k(e):
    kl.config(text="Last: " + e.char)

def c(e):
    rm.config(text="Selected!")

def f():
    t = te.get()
    if t == "":
        mb.showwarning("X", "Missing")
    else:
        rm.config(text="Next: " + t)

te = Entry(w)
te.pack()
te.bind("<Key>", k)

kl = Label(w, text="Key: None")
kl.pack()

rm = Label(w, text="Click here", bg="lightblue")
rm.pack()
rm.bind("<Button-1>", c)

b = Button(w, text="Check", command=f)
b.pack()

w.mainloop()
