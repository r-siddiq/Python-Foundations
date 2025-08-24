################################
# Author: Rahim Siddiq
# Turtle Graphics Exercises
################################

import turtle          
wn = turtle.Screen()
rahim = turtle.Turtle()
siddiq = turtle.Turtle()

### Problem 1 ###
for aColor in ["yellow", "red", "purple", "blue"]:
    rahim.color(aColor)
    rahim.forward(50)
    rahim.left(90)
    siddiq.back(50)
    siddiq.right(90)

### Problem 2 ###
for aColor in ["yellow", "red", "purple", "blue"]:
    rahim.color(aColor)
    rahim.forward(50)
    rahim.right(90)
    siddiq.back(50)
    siddiq.right(90)

### Problem 3 ###
for i in range(15):
    for aColor in ["yellow", "red", "purple", "blue"]:
        rahim.color(aColor)
        rahim.forward(100)
        rahim.left(90)
    rahim.penup()
    rahim.forward(25)
    rahim.right(90)
    rahim.forward(25)
    rahim.left(120)
    rahim.pendown()

### Problem 4 ###
for aColor in ["yellow", "red", "purple", "blue"]:
    for i in range(3):
        rahim.color(aColor)
        rahim.forward(100)
        rahim.left(120)
    rahim.penup()
    rahim.forward(20)
    rahim.right(90)
    rahim.forward(20)
    rahim.left(120)
    rahim.pendown()

wn.exitonclick()