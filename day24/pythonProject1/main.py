# # with open("/Users/csc/Desktop/file.txt") as file:
# #     content = file.read()
# #     print(content)
#
from tkinter import *
#
# def clicked_button():
#
#     new_text = input.get()
#     my_label.config(text=new_text)
#
# window = Tk()
# window.title("FIRST GUI")
# window.minsize(width=500,height=300)
# window.config(padx = 100,pady=150)
#
# my_label = Label(text="miles TO km" ,font=("Arial",10,"bold"))
# my_label.grid(column = 0,row = 0)
# my_label.config(padx=50,pady=50)
#
# button = Button(text="CLICK ME",command=clicked_button)
# button.grid(column = 1,row = 1)
#
# new_button = Button(text = "New Button",command=clicked_button)
# new_button.grid(column = 2,row = 0)
#
# input= Entry(width = 10)
# print(input.get())
# input.grid(column = 3,row = 3)
#
# window.mainloop()

def miles_to_km():
    miles = float(miles_input.get())
    km = miles * 1.609
    km_result_label.config(text=km.__round__(2))

window = Tk()
window.title("Miles to Km")
window.minsize(width=300,height=150)
window.config(padx=50,pady=30)

miles_input = Entry(width=10)
miles_input.grid(column=1,row=0)

is_equal_label = Label(text="is equal to")
is_equal_label.grid(column=0,row=1)

km_result_label = Label(text="0")
km_result_label.grid(column=1,row=1)

miles_label = Label(text="Miles")
miles_label.grid(column=2,row=0)

km_label = Label(text="Km")
km_label.grid(column=2,row=1)

calculate_button = Button(text="Calculate",command=miles_to_km)
calculate_button.grid(column=1,row= 2)

window.mainloop()





