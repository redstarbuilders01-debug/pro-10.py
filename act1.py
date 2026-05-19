import turtle

screen = turtle.Screen()
screen.bgcolor("lightgray") 
screen.setup(500, 500)      
my_turtle = turtle.Turtle()
my_turtle.color("skyblue")  
my_turtle.pensize(5)
my_turtle.speed(3)
for i in range(4):
    my_turtle.forward(100)
    my_turtle.right(90)

turtle.done()


