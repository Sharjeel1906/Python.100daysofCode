BACKGROUND_COLOR = "#B1DDC6"
from tkinter import *
import random
import pandas
current_card = {}
to_learn = {}
try:
    data = pandas.read_csv("data/word_to_learn.csv")
except FileNotFoundError:
    orignal_data = pandas.read_csv("data/french_words.csv")
    to_learn = orignal_data.to_dict(orient="records")
else:
    to_learn = data.to_dict(orient="records")
def next_card():
    global current_card,flip_timer
    window.after_cancel(flip_timer)
    current_card = random.choice(to_learn)
    canvas.itemconfigure(card_title,text="French",fill="black")
    canvas.itemconfigure(card_word,text=current_card["French"],fill="black")
    canvas.itemconfigure(image, image=front_card)
    flip_timer = window.after(3000, func=flip)
def flip():
    global current_card
    canvas.itemconfigure(image,image=back_card)
    canvas.itemconfigure(card_title,text="English",fill="white")
    canvas.itemconfigure(card_word, text=current_card["English"],fill="white")
def is_known():
    to_learn.remove(current_card)
    print(len(to_learn))
    data = pandas.DataFrame(to_learn)
    data.to_csv("data/words_to_learn.csv", index=False)
    next_card()

window = Tk()
window.title("FLASHY")
window.config(padx=40,pady=50,bg=BACKGROUND_COLOR)
flip_timer = window.after(3000, func=flip)

canvas= Canvas(width=800,height=526)
front_card = PhotoImage(file="images/card_front.png")
back_card = PhotoImage(file = "images/card_back.png")
image = canvas.create_image(400,260,image = front_card)
card_title = canvas.create_text(400,150,text="",font=("Arial",40,"italic"))
card_word = canvas.create_text(400,253,text="Word",font=("Arial",60,"bold"))
canvas.config(bg=BACKGROUND_COLOR,highlightthickness=0)
canvas.grid(row=0,column = 0,columnspan = 2,pady=50)

right_image = PhotoImage(file="images/right.png")
right_button = Button(image=right_image,highlightthickness=0,bg=BACKGROUND_COLOR,command=is_known)
right_button.grid(row=1,column = 1)

wrong_image = PhotoImage(file="images/wrong.png")
wrong_button = Button(image=wrong_image,highlightthickness=0,bg=BACKGROUND_COLOR,command=next_card)
wrong_button.grid(row=1,column=0)

next_card()






window.mainloop()