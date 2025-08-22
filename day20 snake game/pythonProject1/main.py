from turtle import Turtle,Screen
import time
screen = Screen()
screen.setup(600,600)
screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0)

snakes = []

snake_1 = Turtle(shape="square")
snake_1.color("white")
snake_1.penup()
snakes.append(snake_1)

snake_2 = Turtle(shape="square")
snake_2.color("white")
snake_2.penup()
snake_2.goto(-20,0)
snakes.append(snake_2)

snake_3= Turtle(shape="square")
snake_3.color("white")
snake_3.penup()
snake_3.goto(-40,0)
snakes.append(snake_3)

is_on = True

while is_on:

    screen.update()
    time.sleep(0.1)
    for snake_num in range(len(snakes)-1, 0, -1):
        new_x = snakes[snake_num-1].xcor()
        new_y = snakes[snake_num-1].ycor()
        snakes[snake_num].goto(new_x,new_y)
    snakes[0].forward(20)















screen.exitonclick()