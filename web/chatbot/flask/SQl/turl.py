import colorsys
import turtle


def draw_petal(pen, x, y, heading, radius, fill_color):
    pen.penup()
    pen.goto(x, y)
    pen.setheading(heading)
    pen.pendown()
    pen.fillcolor(fill_color)
    pen.pencolor(fill_color)
    pen.begin_fill()
    pen.circle(radius, 60)
    pen.left(120)
    pen.circle(radius, 60)
    pen.left(120)
    pen.end_fill()


screen = turtle.Screen()
screen.setup(width=800, height=800)
screen.title("Rainbow Flower")
screen.bgcolor("#10152b")
screen.colormode(1.0)

pen = turtle.Turtle()
pen.speed(0)
pen.hideturtle()

# Draw the stem and leaves first so the flower sits in front.
pen.penup()
pen.goto(0, -260)
pen.setheading(90)
pen.pencolor("#3bb273")
pen.pensize(10)
pen.pendown()
pen.forward(300)
pen.pensize(1)

draw_petal(pen, 0, -125, 35, 55, "#3bb273")
draw_petal(pen, 0, -65, 145, 55, "#3bb273")

# Build a ring of rainbow-colored petals around the flower's center.
for petal in range(12):
    color = colorsys.hsv_to_rgb(petal / 12, 0.85, 1)
    draw_petal(pen, 0, 100, petal * 30, 100, color)

pen.penup()
pen.goto(0, 100)
pen.dot(48, "#ffd166")
pen.dot(18, "#fff3b0")

turtle.done()
