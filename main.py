from turtle import Turtle, Screen, colormode
import colorgram
from random import choice

turtle = Turtle()
turtle.speed(20)
turtle.hideturtle()
colormode(255)

turtle.setheading(225)
turtle.penup()
turtle.forward(300)
turtle.setheading(0)

extracted_colors = colorgram.colorgram.extract('image.webp', 60)
colors = []

for color in extracted_colors:
    colors.append((color.rgb[0], color.rgb[1], color.rgb[2]))

for _ in range(10):
    for __ in range(10):
        turtle.dot(20, choice(colors))
        if __ <= 9:
            turtle.forward(50)
    turtle.setheading(90)
    turtle.forward(50)
    turtle.setheading(180)
    turtle.forward(500)
    turtle.setheading(0)

screen = Screen()
screen.exitonclick()