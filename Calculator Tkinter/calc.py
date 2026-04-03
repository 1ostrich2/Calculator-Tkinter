from tkinter import *
import math
calc = Tk()
calc.title("Calculator")
calc.geometry("350x540")
calc.configure(bg="gray")
calc.resizable(False, False)
expression = ""

calc_frame = Frame(calc, bg="gray")
calc_frame.pack()

equation = StringVar()
equation.set("0")

display_panel = Entry(calc_frame, bg="black", fg= "white", textvariable = equation, font=("times new roman",20,"bold"), justify="right")
display_panel.pack()

def equal_pressed():
    try:
        global expression
        result = str(eval(expression))
        equation.set(result)
        expression = ""

    except:
        equation.set("Error")

def clear():
    global expression
    expression = ""
    equation.set("0")
    
def squared():
    global expression
    result = str( pow( int(display_panel.get()), 2) )
    equation.set(result)
    expression = ""

def sq_root():
    global expression
    result = str(math.sqrt(float(display_panel.get())))
    equation.set(result)
    expression = ""

def cos_func():
    global expression
    result = str( math.cos(float( display_panel.get() ) ) )
    equation.set(result)
    expression = ""

def tan_func():
    global expression
    result = str(math.tan(float(display_panel.get())))
    equation.set(result)
    expression = ""

def sin_func():
    global expression
    result = str(math.sin(float(display_panel.get())))
    equation.set(result)
    expression = ""    

button1 = Button(calc_frame, bg="#3535ad", fg="white", width=8, height=3, text = "1", font=("times new roman",12, "bold"), relief="sunken", command=lambda:press_button(1))
button2 = Button(calc_frame, bg="#3535ad", fg="white", width=8, height=3, text = "2", font=("times new roman",12, "bold"), relief="sunken", command=lambda:press_button(2))
button3 = Button(calc_frame, bg="#3535ad", fg="white", width=8, height=3, text = "3", font=("times new roman",12, "bold"), relief="sunken", command=lambda:press_button(3))
button4 = Button(calc_frame, bg="#3535ad", fg="white", width=8, height=3, text = "4", font=("times new roman",12, "bold"), relief="sunken", command=lambda:press_button(4))
button5 = Button(calc_frame, bg="#3535ad", fg="white", width=8, height=3, text = "5", font=("times new roman",12, "bold"), relief="sunken", command=lambda:press_button(5))
button6 = Button(calc_frame, bg="#3535ad", fg="white", width=8, height=3, text = "6", font=("times new roman",12, "bold"), relief="sunken", command=lambda:press_button(6))
button7 = Button(calc_frame, bg="#3535ad", fg="white", width=8, height=3, text = "7", font=("times new roman",12, "bold"), relief="sunken", command=lambda:press_button(7))
button8 = Button(calc_frame, bg="#3535ad", fg="white", width=8, height=3, text = "8", font=("times new roman",12, "bold"), relief="sunken", command=lambda:press_button(8))
button9 = Button(calc_frame, bg="#3535ad", fg="white", width=8, height=3, text = "9", font=("times new roman",12, "bold"), relief="sunken", command=lambda:press_button(9))
button0 = Button(calc_frame, bg="#3535ad", fg="white", width=8, height=3, text = "0", font=("times new roman",12, "bold"), relief="sunken", command=lambda:press_button(0))
button_add = Button(calc_frame, bg="#3535ad", fg="white", width=8, height=3, text = "+", font=("times new roman",12, "bold"), relief="sunken", command=lambda:press_button("+"))
button_minus = Button(calc_frame, bg="#3535ad", fg="white", width=8, height=3, text = "-", font=("times new roman",12, "bold"), relief="sunken", command=lambda:press_button("-"))
button_product = Button(calc_frame, bg="#3535ad", fg="white", width=8, height=3, text = "*", font=("times new roman",12, "bold"), relief="sunken", command=lambda:press_button("*"))
button_div = Button(calc_frame, bg="#3535ad", fg="white", width=8, height=3, text = "/", font=("times new roman",12, "bold"), relief="sunken", command=lambda:press_button("/"))
button_power = Button(calc_frame, bg="#3535ad", fg="white", width=8, height=3, text = "x²", font=("times new roman",12, "bold"), relief="sunken", command=squared)
button_sqrt = Button(calc_frame, bg="#3535ad", fg="white", width=8, height=3, text = "√", font=("times new roman",12, "bold"), relief="sunken", command=sq_root)
button_decimal = Button(calc_frame, bg="#3535ad", fg="white", width=8, height=3, text = ".", font=("times new roman",12, "bold"), relief="sunken", command=lambda:press_button("."))
button_equal = Button(calc_frame, bg="#3535ad", fg="white", width=17, height=3, text = "=", font=("times new roman",12, "bold"), relief="sunken", command=equal_pressed)
button_clear = Button(calc_frame, bg="#3535ad", fg="white", width=8, height=3, text = "C", font=("times new roman",12, "bold"), relief="sunken", command=clear)
button_cos = Button(calc_frame, bg="#3535ad", fg="white", width=8, height=3, text = "COS", font=("times new roman",12, "bold"), relief="sunken", command=cos_func)
button_tan = Button(calc_frame, bg="#3535ad", fg="white", width=17, height=3, text = "TAN", font=("times new roman",12, "bold"), relief="sunken", command=tan_func)
button_sin = Button(calc_frame, bg="#3535ad", fg="white", width=8, height=3, text = "SIN", font=("times new roman",12, "bold"), relief="sunken", command=sin_func)

def press_button(button):
    global expression
    expression += str(button)
    equation.set(expression)
    
display_panel.grid(row=0, column = 0, columnspan = 4, ipady = 20, ipadx = 20, pady = 15)
button1.grid(row=1, column = 0)
button2.grid(row=1, column = 1)
button3.grid(row=1, column = 2)
button4.grid(row=2, column = 0)
button5.grid(row=2, column = 1)
button6.grid(row=2, column = 2)
button7.grid(row=3, column = 0)
button8.grid(row=3, column = 1)
button9.grid(row=3, column = 2)
button0.grid(row=4, column = 1)
button_add.grid(row=1, column = 3)
button_minus.grid(row=2, column = 3)
button_product.grid(row=3, column = 3)
button_div.grid(row=4, column = 3)
button_decimal.grid(row=4, column = 0)
button_clear.grid(row=4, column = 2)
button_power.grid(row=5, column = 0)
button_sqrt.grid(row=5, column = 1)
button_equal.grid(row=5, column = 2, columnspan = 2)
button_cos.grid(row=6, column = 3)
button_tan.grid(row=6, column = 1, columnspan = 2)
button_sin.grid(row=6, column = 0)


calc.mainloop()