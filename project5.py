import turtle
import time

t = turtle.Turtle()
t.shape("square")
t.color("blue")
t.penup()

screen = turtle.Screen()
screen.bgcolor("lightgrey")
t.goto(-200, 0)

for i in range(100):
    t.forward(5)
    time.sleep(0.05)

turtle.done()