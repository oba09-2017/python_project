import turtle

# Geometry of the spiral: the step length grows by STEP_GROWTH each turn,
# and the heading advances by ANGLE_STEP degrees.
START_LENGTH = 0
STEP_GROWTH = 3
ANGLE_STEP = 1
MAX_ANGLE = 210


def main():
    screen = turtle.Screen()
    screen.bgcolor("black")

    pen = turtle.Turtle()
    pen.pencolor("white")
    pen.speed(0)
    pen.penup()
    pen.goto(0, 200)
    pen.pendown()

    length = START_LENGTH
    angle = 0
    while angle < MAX_ANGLE:
        pen.forward(length)
        pen.right(angle)
        length += STEP_GROWTH
        angle += ANGLE_STEP

    pen.hideturtle()
    screen.mainloop()


if __name__ == "__main__":
    main()
