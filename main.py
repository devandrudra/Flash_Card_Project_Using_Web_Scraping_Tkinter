from tkinter import *
import random
import pandas as pd
df = pd.read_csv("to_learn.csv")
my_dict= df.to_dict(orient= "records")
print(my_dict)

curr_card = {}

def next_text():
    global curr_card, flip_timer
    window.after_cancel(flip_timer)
    curr_card= random.choice(my_dict)
    canvas.itemconfig(title, text= "Hindi", fill = "black")
    canvas.itemconfig(word, text=curr_card["HindiWord"], fill = "black")
    canvas.itemconfig(card_background, image=card_front_img)
    flip_timer= window.after(3000, func=flip_card)

def flip_card():
    canvas.itemconfig(title, text="English",  fill = "white")
    canvas.itemconfig(word, text=curr_card["English"], fill = "white")
    canvas.itemconfig(card_background, image= card_back_img)

def is_known():
    my_dict.remove(curr_card)
    next_text()
    data= pd.DataFrame(my_dict)
    data.to_csv("to_learn.csv")



window = Tk()
window.title("Flashy")
window.config(padx = 50, pady = 50, bg = "#B1DD66")

flip_timer= window.after(3000, func= flip_card)


canvas = Canvas(width= 800, height = 526, bg= "#B1DD66", highlightthickness= False)
card_front_img = PhotoImage(file = "card_front.png")
card_back_img= PhotoImage(file= "card_back.png")
card_background= canvas.create_image(400, 265, image = card_front_img)
title = canvas.create_text(400, 200, text= "Title", font= ("Ariel", 40, "italic"))
word= canvas.create_text(400, 300, text= "Word", font= ("Ariel", 60, "italic"))

canvas.config(bg = "#B1DD66", highlightthickness= False)
canvas.grid(row= 0, column= 0, columnspan= 2)

wrong_img= PhotoImage(file = "wrong.png")
wrong_button= Button(image= wrong_img, command= next_text)
wrong_button.grid(row = 1, column= 0)

right_img= PhotoImage(file= "right.png")
right_button= Button(image= right_img, command= is_known)
right_button.grid(row = 1, column= 1)


next_text()


window.mainloop()