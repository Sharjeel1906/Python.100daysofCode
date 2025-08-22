import turtle
from turtle import Turtle,Screen
import random
screen = Screen()
screen.setup(height=500,width=600)
user_bet = screen.textinput(title="Make your bet",prompt="who will win? write color of turtle ")
is_race_on = False
all_turtle = []

timy = Turtle(shape="turtle")
timy.penup()
timy.goto(x= -290,y = 120)
timy.color("red")
all_turtle.append(timy)

tomy = Turtle(shape="turtle")
tomy.penup()
tomy.goto(x= -290,y = -150)
tomy.color("green")
all_turtle.append(tomy)


caty = Turtle(shape="turtle")
caty.penup()
caty.goto(x= -290,y = -100)
caty.color("yellow")
all_turtle.append(caty)

pupy = Turtle(shape="turtle")
pupy.penup()
pupy.goto(x= -290,y = -50)
pupy.color("orange")
all_turtle.append(pupy)

lufi = Turtle(shape="turtle")
lufi.penup()
lufi.goto(x= -290,y = 2)
lufi.color("blue")
all_turtle.append(lufi)

luci = Turtle(shape="turtle")
luci.penup()
luci.goto(x= -290,y = 60)
luci.color("brown")
all_turtle.append(luci)

if user_bet:
    is_race_on = True

while is_race_on:
    for turtle in all_turtle:
        if turtle.xcor()>280:
            is_race_on = False
            wining_color = turtle.pencolor()
            if wining_color == user_bet:
                print(f"You 've Won! The wining color is {wining_color}")
            else:
                print(f"You 've Lost! The wining color is {wining_color}")
        rand_dist = random.randint(0,10)
        turtle.forward(rand_dist)


screen.exitonclick()