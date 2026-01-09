import turtle
from PIL import Image
import random


img1 = Image.open('countries.gif')
resized_img1 = img1.resize((170, 170))
resized_img1.save('img1.gif')

bg_tab2 = Image.open('world2.gif')
resized_bg_tab2 = bg_tab2.resize((900, 800))
resized_bg_tab2.save('bgtab2.gif')



#tab 2
def switch_screen2(x, y):
  # Create a new screen
  s1.clear()
  s2 = turtle.Screen()
  s2.setup(1.0, 1.0)
  s2.bgpic("bgtab2.gif")

  #tab 3 (locations tab)
  def switch_screen3(x, y):
    s2.clear()
    s3 = turtle.Screen()
    s3.setup(1.0, 1.0)
    s3.bgcolor("yellow")


    text1 = turtle.Turtle()
    text1.hideturtle()
    text1.speed(0)
    text1.write("questionnaire tab", align="center", font=("Arial", 24, "normal"))


  # first block
  text1 = turtle.Turtle()
  text1.speed(0)
  text1.width(2)
  text1.hideturtle()
  text1.pencolor("white")
  text1.penup()
  text1.goto(-200, 200)
  text1.fillcolor("white")
  text1.pendown()
  text1.begin_fill()
  for _ in range(4):
    text1.forward(175)
    text1.right(90)
  text1.end_fill()
  img1 = turtle.Turtle()
  turtle.addshape("img1.gif")
  img1.shape("img1.gif")
  img1.penup()
  img1.goto(-112, 110)
  btn1 = turtle.Turtle()
  btn1.speed(0)
  btn1.penup()
  btn1.fillcolor("white")
  btn1.goto(-150, 15)
  btn1.begin_fill()
  btn1.forward(80)
  btn1.left(90)
  btn1.forward(30)
  btn1.left(90)
  btn1.forward(80)
  btn1.left(90)
  btn1.forward(30)
  btn1.end_fill()
  btn1.hideturtle()
  text1.penup()
  text1.pencolor("black")
  text1.hideturtle()
  text1.goto(-110, 22)
  text1.write("LOCATIONS", align="center", font=("Courier", 9, "bold"))
  img1.onclick(switch_screen3)
  btn1.onclick(switch_screen3)
  text1.onclick(switch_screen3)






  text2 = turtle.Turtle()
  text2.speed(0)
  text2.width(2)
  text2.hideturtle()
  text2.penup()
  text2.pencolor("white")
  text2.goto(10, 200)
  text2.pendown()
  text2.fillcolor("white")
  text2.begin_fill()
  for _ in range(4):
    text2.forward(175)
    text2.right(90)
  text2.end_fill()
  btn2 = turtle.Turtle()
  btn2.speed(0)
  btn2.penup()
  btn2.fillcolor("white")
  btn2.goto(58, 35)
  btn2.begin_fill()
  btn2.forward(80)
  btn2.left(90)
  btn2.forward(30)
  btn2.left(90)
  btn2.forward(80)
  btn2.left(90)
  btn2.forward(30)
  btn2.end_fill()
  btn2.hideturtle()
  text2.penup()
  text2.hideturtle()
  text2.goto(100, 40)
  text2.pencolor("brown")
  text2.write("TEXT", align="center", font=("Courier", 10, "bold"))

  text3 = turtle.Turtle()
  text3.speed(0)
  text3.width(2)
  text3.hideturtle()
  text3.penup()
  text3.pencolor("white")
  text3.goto(-200, -10 )
  text3.pendown()
  text3.fillcolor("white")
  text3.begin_fill()
  for _ in range(4):
    text3.forward(175)
    text3.right(90)
  text3.end_fill()
  btn3 = turtle.Turtle()
  btn3.speed(0)
  btn3.penup()
  btn3.fillcolor("white")
  btn3.goto(-150, -175)
  btn3.begin_fill()
  btn3.forward(80)
  btn3.left(90)
  btn3.forward(30)
  btn3.left(90)
  btn3.forward(80)
  btn3.left(90)
  btn3.forward(30)
  btn3.end_fill()
  btn3.hideturtle()
  text3.penup()
  text3.hideturtle()
  text3.goto(-110, -170)
  text3.pencolor("brown")
  text3.write("TEXT", align="center", font=("Courier", 10, "bold"))




  text4 = turtle.Turtle()
  text4.speed(0)
  text4.width(2)
  text4.hideturtle()
  text4.penup()
  text4.pencolor("white")
  text4.goto(10, -10)
  text4.pendown()
  text4.fillcolor("white")
  text4.begin_fill()
  for _ in range(4):
    text4.forward(175)
    text4.right(90)
  text4.end_fill()
  btn4 = turtle.Turtle()
  btn4.speed(0)
  btn4.penup()
  btn4.fillcolor("white")
  btn4.goto(58, -175)
  btn4.begin_fill()
  btn4.forward(80)
  btn4.left(90)
  btn4.forward(30)
  btn4.left(90)
  btn4.forward(80)
  btn4.left(90)
  btn4.forward(30)
  btn4.end_fill()
  btn4.hideturtle()
  text4.penup()
  text4.hideturtle()
  text4.goto(100, -170)
  text4.pencolor("brown")
  text4.write("TEXT", align="center", font=("Courier", 10, "bold"))







#tab1
# Fullscreen the canvas
s1 = turtle.Screen()
s1.setup(1.0, 1.0)
s1.bgcolor("lightblue")

# Begin!
turtle.hideturtle()

earth = turtle.Turtle()
turtle.addshape("earth.gif")
earth.shape("earth.gif")

t = turtle.Turtle()
t.hideturtle()
t.pencolor("brown")

t.penup()
t.goto(0, 160)
t.write("Let's play and learn geography!", False, align="center", font=("Courier", 14, "normal"))

t.goto(0, -165)
t.write('Click the globe to learn about your choice of country!', False, align='center', font=('Courier', 9, 'normal'))

text = turtle.Turtle()
text.penup()
text.hideturtle()


def click_the_globe(x, y):
  text.clear()  # Clear previous information
  text.pencolor("white")
  text.goto(-18, -40)
  text.write("India", align="center", font=("Courier", 10, "bold"))
  text.goto(45, -50)
  text.write("Vietnam", align="center", font=("Courier", 10, "bold"))

earth.onclick(click_the_globe)


# Button click

arrow = turtle.Turtle()
arrow.shape("arrow")
arrow.pencolor("red")
arrow.fillcolor("black")
arrow.penup()
arrow.goto(-50, -185)



btn = turtle.Turtle()
btn.hideturtle()
btn.penup()
btn.speed(0)
btn.fillcolor("grey")
btn.goto(-35, -200)
btn.begin_fill()
btn.forward(70)
btn.left(90)
btn.forward(30)
btn.left(90)
btn.forward(70)
btn.left(90)
btn.forward(30)
btn.end_fill()



btn_write = turtle.Turtle()
btn_write.hideturtle()
btn_write.penup()
btn_write.goto(0, -190)
btn_write.pencolor("white")
btn_write.write("Asia Games", align="center", font=("Courier", 8, "bold"))
arrow.onclick(switch_screen2)






turtle.mainloop()
