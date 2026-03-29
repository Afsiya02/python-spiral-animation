from turtle import *
from colorsys import *

bgcolor("Black")
speed(0)
pensize(2)

h = 0

for i in range(250):
    # smooth color transition ( Purple - Green - Yellow )
    c = hsv_to_rgb(h, 1, 1)
    color(c)
    h += 0.01

    forward(i * 0.7)
    left(137) # golden angle (very unique pattern)

    circle(50, 40)

done()
