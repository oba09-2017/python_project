"""Draws a colourful turtle spiral: each shape is filled with the next hue."""
import turtle as t
import colorsys

SHAPES = 250            # number of shapes to draw
HUE_START = 0.0         # starting hue (0..1)
HUE_STEP = 0.004        # hue increment per shape -> one full rainbow sweep
SATURATION = 1.0        # colour intensity (0..1)
BRIGHTNESS = 1.0        # colour brightness (0..1)
STEP = 7                # forward distance per shape
TURN = 100              # left turn per shape (degrees)
RADIUS = 30             # main circle radius
TRAIL_RADIUS = RADIUS // 2
SCREEN_UPDATE_EVERY = 100


def colour_for_index(index):
    """Return the RGB fill colour (each channel 0..1) for shape `index`."""
    hue = (HUE_START + index * HUE_STEP) % 1.0
    return colorsys.hsv_to_rgb(hue, SATURATION, BRIGHTNESS)


def draw_spiral():
    t.bgcolor("black")
    t.tracer(SCREEN_UPDATE_EVERY)
    t.pensize(1)

    for index in range(SHAPES):
        colour = colour_for_index(index)
        t.fillcolor(colour)
        t.pencolor(colour)

        t.begin_fill()
        t.fd(STEP)
        t.lt(TURN)
        t.circle(RADIUS)

        for _ in range(2):
            t.circle(RADIUS, 90)
            t.circle(TRAIL_RADIUS, 90)

        t.end_fill()

    t.hideturtle()
    t.update()
    t.done()


if __name__ == "__main__":
    draw_spiral()
