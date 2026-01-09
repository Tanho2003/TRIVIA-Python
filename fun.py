import turtle

# Fullscreen the canvas
s1 = turtle.Screen()
s1.setup(1.0, 1.0)
s1.bgcolor("blue")

# Function to display information about the selected country
def display_country_info(country_name):
    info_turtle.clear()  # Clear previous information
    info_turtle.penup()
    info_turtle.goto(0, -200)
    info_turtle.write(f"Learn about {country_name}!", align="center", font=("Courier", 12, "normal"))

# Function to handle button click
def button_clicked(x, y):
    display_country_info("Asia Games")

# Set up information turtle
info_turtle = turtle.Turtle()
info_turtle.hideturtle()
info_turtle.pencolor("black")
info_turtle.penup()
info_turtle.goto(0, -200)

# Set up button
btn = turtle.Turtle()
btn.penup()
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
btn.hideturtle()

btn.goto(0, -190)
btn.pencolor("white")
btn.write("Asia Games", align="center", font=("Courier", 8, "normal"))

# Set up button click event
btn.onclick(button_clicked)

turtle.mainloop()
