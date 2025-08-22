from turtle import Screen,Turtle
from padlle import Peddle
from ball import Ball
from scoreboard import Scoreboard
scoreboard = Scoreboard()
import time

screen = Screen()
screen.bgcolor("black")
screen.setup(height=600,width=800)
screen.tracer(0)

r_paddle = Peddle((350,0))
l_paddle = Peddle((-350,0))
ball = Ball()

screen.listen()
screen.onkey(fun=r_paddle.upward,key="u")
screen.onkey(r_paddle.downward,"d")

screen.onkey(fun=l_paddle.upward,key="w")
screen.onkey(l_paddle.downward,"x")

is_on = True
while is_on:
    time.sleep(0.1)
    screen.update()
    ball.move()

    if ball.ycor()>280 or ball.ycor()<-280:
        ball.bounce_y()

    if ball.distance(r_paddle)<50 and ball.xcor()>320 or ball.distance(l_paddle)<50 and ball.xcor()< -320:
        ball.bounce_x()

    if ball.xcor() > 380:
        scoreboard.l_point()
        ball.reset_position()

    if ball.xcor() < -380:
        ball.reset_position()
        scoreboard.r_point()


screen.exitonclick()