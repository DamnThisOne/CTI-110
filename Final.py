import random
import time
import turtle



window = turtle.Screen()
window.setup(width=600, height=600)


baba = turtle.Turtle()
baba.pensize(7)
baba.pencolor("red")


border = turtle.Turtle()
border.color("black")
border.pensize(9)

border.speed(800)
border.penup()
border.goto(-280, 280)
border.pendown()

for _ in range(3):
    border.left(90)
    border.backward(550)

border.left(90)
border.backward(490)
border.right(90)
border.forward(200)
border.left(90)
border.forward(200)
border.left(90)
border.forward(30)
border.backward(70)
border.right(90)
border.forward(100)
border.right(90)
border.forward(50)
border.penup()
border.forward(70)
border.pendown()
border.forward(100)
border.right(90)
border.forward(30)
border.backward(60)
border.forward(120)
border.backward(30)
border.right(90)
border.forward(100)
border.penup()
border.forward(70)
border.pendown()
border.left(90)
border.forward(90)
border.right(90)
border.forward(40)
border.left(90)
border.forward(100)
border.penup()
border.forward(50)
border.pendown()
border.left(90)
border.forward(210)
border.left(90)
border.forward(100)
baba.left(90)




def forward():
    baba.forward(20)


def left():
  baba.left(30)
  baba.forward(10)

def right():
  baba.right(30)
  baba.forward(10)

def backward():
  baba.forward(-20)



window.onkey(forward, "Up")
window.onkey(left, "Left")
window.onkey(right, "Right")
window.onkey(backward, "Down")
window.listen()



window.mainloop()