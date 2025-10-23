import turtle

# set up the screen
turtle.bgcolor("white")
screen = turtle.Screen()
screen.title("Heart Shape")

# Create a turtle for drawing the heart
heart_turtle = turtle.Turtle()
heart_turtle.shape("triangle")
heart_turtle.speed(1) #Moderate speed
heart_turtle.color("red")

# start drawing the heart shape
heart_turtle.begin_fill() # Optional : begin filling the heart with color

# Move turtle to starting position
heart_turtle.penup()
heart_turtle.goto(0, -100)
heart_turtle.pendown()

# Draw the left curve of the heart
heart_turtle.left(50)
heart_turtle.forward(133)
heart_turtle.circle(50, 200)

# Draw the top of the heart
heart_turtle.right(140)

# Draw the right curve of the heart 
heart_turtle.circle (50, 200)
heart_turtle.forward(133)

heart_turtle.end_fill() # Optional : end filling the heart with color

turtle.done()

