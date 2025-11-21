import turtle
from math import sqrt


t = turtle.Turtle()

a = 50

t.forward(a)
t.right(90)
t.forward(a)
t.right(135)
t.forward(sqrt(a**2 + a**2))


turtle.done()