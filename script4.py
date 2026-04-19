from turtle import *
from colorsys import *

bgcolor("black")
speed(0)
pensize(3)

h = 0

def color_random():
    global h
    color(hsv_to_rgb(h, 1, 1))
    h += 0.02

def linea(x1, y1, x2, y2):
    penup()
    goto(x1, y1)
    pendown()
    goto(x2, y2)

# M
color_random()
linea(-350, -100, -350, 100)
linea(-350, 100, -320, 40)
linea(-320, 40, -290, 100)
linea(-290, 100, -290, -100)

# A
color_random()
linea(-260, -100, -235, 100)
linea(-210, -100, -235, 100)
linea(-250, 0, -220, 0)

# R
color_random()
linea(-180, 100, -180, -100)
linea(-180, 100, -130, 100)
linea(-180, 0, -130, 0)
linea(-130, 100, -130, 0)
linea(-180, 0, -130, -100)

# I
color_random()
linea(-100, 100, -50, 100)
linea(-75, 100, -75, -100)
linea(-100, -100, -50, -100)

# O
color_random()
penup()
goto(-10, 0)
pendown()
circle(50)

# D
color_random()
linea(80, 100, 80, -100)
linea(80, 100, 130, 50)
linea(130, 50, 130, -50)
linea(130, -50, 80, -100)

# U
color_random()
linea(160, 100, 160, -50)
linea(160, -50, 210, -50)
linea(210, -50, 210, 100)

# A
color_random()
linea(240, -100, 265, 100)
linea(290, -100, 265, 100)
linea(250, 0, 280, 0)

# R
color_random()
linea(320, 100, 320, -100)
linea(320, 100, 370, 100)
linea(320, 0, 370, 0)
linea(370, 100, 370, 0)
linea(320, 0, 370, -100)

# T
color_random()
linea(400, 100, 460, 100)
linea(430, 100, 430, -100)

# E
color_random()
linea(490, 100, 490, -100)
linea(490, 100, 540, 100)
linea(490, 0, 530, 0)
linea(490, -100, 540, -100)

hideturtle()
done()
