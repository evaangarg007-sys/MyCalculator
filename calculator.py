
# A basic calculator created using Turtle and Tkinter and Python.
from flask import Flask
app=Flask("MyCalculator")
@app.route("/")
def home():
        return "<h1>Hello from Python!</h1>"

if "MyCalculator=="__main__":
    app.run(debug=True)
import tkinter as tk

window = tk.Tk()

window.title("My Calculator")
window.geometry("460x600")
window.config(bg="lightgray")

def bs():
    current=display.get()
    display.delete(0,tk.END)
    display.insert(0,current[:-1])

def kb(a):
    key = a.keysym
    char = a.char

    if key in ("Return", "KP_Enter"):
        calculate()
    elif key == "BackSpace":
        bs()
    elif key == "Escape":
        ac()
    elif char in "1234567890/*+-.":
        number_click(char)

    return "break"


def ac():
    current=display.get()
    display.delete(0,tk.END)

def calculate():
    current = display.get()

    try:
        answer = eval(current)

        display.delete(0, tk.END)
        display.insert(tk.END, str(answer))

    except (SyntaxError, ZeroDivisionError, TypeError, NameError):
        display.delete(0, tk.END)
        display.insert(tk.END, "Error")
        
display = tk.Entry(
    window,
    font=("Arial", 30),
    justify="right",
    bd=5,
    relief="groove"
)

display.grid(
    row=0,
    column=0,
    columnspan=13,
    padx=5,
    pady=25,

)

display.bind("<Key>",kb)
display.focus_set()


def number_click(number):
    display.insert(tk.END, number)

# ---------------- NUMBER BUTTONS ----------------

numbers = [
    ("1", 1, 0),
    ("2", 1, 1),
    ("3", 1, 2),

    ("4", 2, 0),
    ("5", 2, 1),
    ("6", 2, 2),

    ("7", 3, 0),
    ("8", 3, 1),
    ("9", 3, 2),

    (".", 4, 0)
]
operators= [
    ("+",1,3),
    ("-",2,3),
    ("*",3,3),
    ("/",4,3)
]
for text, row, column in operators:
    button = tk.Button(
       window,
     text=text,
     font=("Arial", 20,),
     width=6,
     height=2,
     bg="orange",
     fg="#525267",
     relief="raised",
     bd=2,
     command=lambda x=text: number_click(x)
     )
    button.grid(
     row=row,
     column=column,
      padx=1,
      pady=5
    )
backspace= [
    ("⌫",5,1)
   
   
]
for text, row, column in backspace:
    button = tk.Button(
       window,
     text=text,
     font=("Arial", 20,),
     width=6,
     height=2,
     bg="grey",
     fg="#172033",
     relief="raised",
     bd=2,
     command=lambda x=text: bs()
     )
    button.grid(
     row=row,
     column=column,
      padx=1,
      pady=5
    )
clear=[
 ("AC",5,0),
]
for text, row, column in clear:
    button = tk.Button(
       window,
     text=text,
     font=("Arial", 20,),
     width=6,
     height=2,
     bg="red",
     fg="#172033",
     relief="raised",
     bd=2,
     command=lambda x=text: ac()
     )
    button.grid(
     row=row,
     column=column,
      padx=1,
      pady=5
    )

for text, row, column in numbers:

    button = tk.Button(
        window,
        text=text,
        font=("Arial", 20,),
        width=6,
        height=2,
        bg="white",
        fg="#172033",
        relief="raised",
        bd=2,
        command=lambda x=text: number_click(x)
    )

    button.grid(
        row=row,
        column=column,
        padx=1,
        pady=5
    )

equals = tk.Button(
    window,
    text="=",
    font=("Arial", 20),
    width=14,
    height=2,
    bg="#06900F",
    fg="#010009",
    relief="raised",
    bd=2,
    command=lambda:calculate()
)

equals.grid(
    row=5,
    column=2,
    columnspan=2,
    padx=1,
    pady=5
)
# ---------------- ZERO BUTTON ----------------

zero_button = tk.Button(
    window,
    text="0",
    font=("Arial", 20),
    width=13,
    height=2,
    bg="white",
    fg="#172033",
    relief="raised",
    bd=2,
    command=lambda: number_click("0")
)

zero_button.grid(
    row=4,
    column=1,
    columnspan=2,
    padx=1,
    pady=5
)
window.mainloop()