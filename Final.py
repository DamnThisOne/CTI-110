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

border.speed(300)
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
border.backward(60)
border.right(90)
border.forward(100)
border.right(90)
border.forward(50)
border.backward(50)
border.left(90)
border.backward(100)
border.right(90)





def forward():
    baba.forward(20)
    window.update()
def left():
  baba.left(30)
  baba.forward(10)
  window.update()
def right():
  baba.right(30)
  baba.forward(10)
  window.update()
def backward():
   baba.forward(-20)
   window.update()


window.onkey(forward, "Up")
window.onkey(left, "Left")
window.onkey(right, "Right")
window.onkey(backward, "Down")
window.listen()



window.mainloop()