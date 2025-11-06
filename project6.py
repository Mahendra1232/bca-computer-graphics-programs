import turtle
import time

win = turtle.Screen()
win.title("2D Bouncing Ball Animation")
win.bgcolor("lightyellow")
win.setup(width=600, height=400)

ball = turtle.Turtle()
ball.shape("circle")
ball.color("red")
ball.penup()
ball.speed(0)

dx, dy = 2, 2

while True:
    x, y = ball.xcor(), ball.ycor()
    ball.setx(x + dx)
    ball.sety(y + dy)

    if x > 290 or x < -290:
        dx *= -1
    if y > 190 or y < -190:
        dy *= -1

    time.sleep(0.01)