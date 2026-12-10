import tkinter as tk


def GetNumbers():
    #Reads both entry boxes; returns None if either isn't a number
    try:
        a = float(txtNo1.get())
        b = float(txtNo2.get())
        message.config(text="")
        return a, b
    except ValueError:
        message.config(text="Please enter valid numbers!")
        return None


def Add():
    numbers = GetNumbers()
    if numbers:
        a, b = numbers
        answer.config(text=f"Answer: {a + b:g}")


def Subtract():
    numbers = GetNumbers()
    if numbers:
        a, b = numbers
        answer.config(text=f"Answer: {a - b:g}")


def Multiply():
    numbers = GetNumbers()
    if numbers:
        a, b = numbers
        answer.config(text=f"Answer: {a * b:g}")


def Solve():
    #Solves ax + b = c for x
    try:
        a = float(txtA.get())
        b = float(txtB.get())
        c = float(txtC.get())
    except ValueError:
        xAnswer.config(text="Please enter valid numbers!")
        return
    if a == 0:
        xAnswer.config(text="a can't be 0")
        return
    x = (c - b) / a
    xAnswer.config(text=f"x = {x:g}")



#creating the window object
root=tk.Tk()
root.title("My First Tkinter App")


Lbl1 = tk.Label(root, text="First Number:").grid(row=0, column=0, padx=8, pady=6)
Lbl2 = tk.Label(root, text="Second Number:").grid(row=3, column=0, padx=8, pady=6)

txtNo1 = tk.Entry(root)
txtNo1.grid(row=0,column=3,padx=8,pady=6)
txtNo2 = tk.Entry(root)
txtNo2.grid(row=3,column=3,padx=8,pady=6)

BtnAdd = tk.Button(root, text='+', width=4, command=Add)
BtnAdd.grid(row=6,column=0,padx=4,pady=6)
BtnSubtract = tk.Button(root, text='-', width=4, command=Subtract)
BtnSubtract.grid(row=6,column=1,padx=4,pady=6)
BtnMultiply = tk.Button(root, text='x', width=4, command=Multiply)
BtnMultiply.grid(row=6,column=2,padx=4,pady=6)

answer = tk.Label(root,text="-Answer-")
answer.grid(row=7,column=0)
message = tk.Label(root, text="")
message.grid(row=0,column=8)

#Algebra part: ax + b = c
LblEquation = tk.Label(root, text="Solve ax + b = c").grid(row=8, column=0, padx=8, pady=6)

LblA = tk.Label(root, text="a:").grid(row=9, column=0, padx=8, pady=6)
txtA = tk.Entry(root)
txtA.grid(row=9,column=3,padx=8,pady=6)
LblB = tk.Label(root, text="b:").grid(row=10, column=0, padx=8, pady=6)
txtB = tk.Entry(root)
txtB.grid(row=10,column=3,padx=8,pady=6)
LblC = tk.Label(root, text="c:").grid(row=11, column=0, padx=8, pady=6)
txtC = tk.Entry(root)
txtC.grid(row=11,column=3,padx=8,pady=6)

BtnSolve = tk.Button(root, text='Solve', command=Solve)
BtnSolve.grid(row=12,column=0,padx=4,pady=6)

xAnswer = tk.Label(root,text="x = ?")
xAnswer.grid(row=13,column=0)




















































#Builds the window
root.mainloop()