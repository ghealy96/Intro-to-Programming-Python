mport turtle
import random


def draw_square(t, length):
    """Draws a square with the given side length."""
    for _ in range(4):
        t.forward(length)
        t.left(90)

def draw_circle(t, radius):
    """Draws a circle with the given radius."""
    t.circle(radius)

def draw_polygon(t, sides, length):
    """Draws a regular polygon with a given number of sides and side length."""
    angle = 360 / sides
    for _ in range(sides):
        t.forward(length)
        t.left(angle)

def draw_pumpkin(t, x, y, radius):
    """Draws a pumpkin (orange circle) at the given (x, y) location with a green stem."""
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.fillcolor("orange")
    t.begin_fill()
    t.circle(radius)
    t.end_fill()

    # Drawing the stem
    t.penup()
    t.goto((x+((radius//5)/2)), (y+radius*2))
    t.pendown()
    t.fillcolor("green")
    t.begin_fill()
    t.left(90)  # Point upwards
    t.forward(radius // 2)
    t.left(90)
    t.forward(radius // 5)
    t.left(90)
    t.forward(radius // 2)
    t.left(90)
    t.forward(radius // 5)
    t.end_fill()

def draw_eye(t, x, y, size):
    """Draws one triangular eye at the given (x, y) position."""
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.fillcolor("yellow")
    t.begin_fill()
    draw_polygon(t, 3, size)
    t.end_fill()

def draw_mouth(t, x, y, width):
    """Draws a jagged mouth using a series of connected lines."""
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.fillcolor("yellow")
    t.begin_fill()
    t.left(60)
    for _ in range(5):  # Create a simple zigzag mouth
        t.right(120)
        t.forward(width // 5)
        t.left(120)
        t.forward(width // 5)
    t.end_fill()
    t.right(60)

def draw_star(t, x, y, size):
    """Draws a star at the given (x, y) position."""
    t.penup()
    t.goto(x, y+size)
    t.pendown()
    t.fillcolor("white")
    t.begin_fill()
    for _ in range(5):
        t.forward(size)
        t.right(144)  # 144 degrees is the angle to form a star
    t.end_fill()

def draw_sky(t, num_stars,base):
    """Draws a starry sky with the given number of stars."""
    for _ in range(num_stars):
        x = random.randint(-300, 300)
        y = random.randint(base, 300)
        size = random.randint(10, 30)
        draw_star(t, x, y, size)

def get_y(radius , y):
    return y+radius

def get_x(radius , x , i):
    #print(x)
    #print((radius/2) * ((-1) ** i))
    #print(x - ((radius/2) *(-1)**i))
    return x - ((radius/2) *(-1)**i) - (i*radius/5)

def draw_pumpkin_main(t,x,y,radius):
    draw_pumpkin(t,x,y,radius)
    for i in range(2):
        draw_eye(t, get_x(radius,x,i) , get_y(radius,y) , 30)
    draw_mouth(t, get_x(radius,x,0), (y+radius/2), radius)  # Mouth

def draw_night_sky(base):
    x = screen.window_width()
    y = screen.window_height()
    t.penup()
    t.goto(-x/2, y/2)
    t.pendown()
    t.fillcolor("black")
    t.begin_fill()
    for i in range(2):
        t.forward(x)
        t.right(90)
        t.forward((y/2-base))
        t.right(90)
    t.end_fill()

def draw_scenary():
    y=random.randint(-300, -200)

    draw_pumpkin_main(t,-150,y,100)
    draw_pumpkin_main(t, 0, y, 80)
    draw_pumpkin_main(t, 150, y, 100)

    draw_night_sky(y+300)
    draw_sky(t, 30,y+300)# Draw the night sky

def initilize(): # Create a turtle object
    global t
    t = turtle.Turtle()

    # Hide the turtle and set speed
    t.speed(10)  # 1 is slow, 10 is fast, 0 is instant
    t.hideturtle()
    global screen
    screen = turtle.Screen()# Create a window to draw in
    screen.bgcolor("darkgreen")
    # Set the width and height of the screen
    screen.setup(width=600, height=600)
    # Clear the screen
    t.clear()


initilize()
draw_scenary()



turtle.exitonclick()



