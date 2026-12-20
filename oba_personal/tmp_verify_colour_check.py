"""Runs _colour_check.py against a stubbed turtle so no window blocks the test."""
import sys
import types

LOG = []


class FakeTurtle:
    def __init__(self):
        self._angle = 0.0
        self._pos = (0.0, 0.0)
        self._heading = 0.0

    def pencolor(self, colour):
        LOG.append(("pencolor", colour))

    def speed(self, value):
        LOG.append(("speed", value))

    def penup(self):
        LOG.append(("penup", None))

    def pendown(self):
        LOG.append(("pendown", None))

    def goto(self, x, y):
        self._pos = (x, y)
        LOG.append(("goto", (x, y)))

    def forward(self, distance):
        LOG.append(("forward", distance))

    def right(self, angle):
        LOG.append(("right", angle))

    def hideturtle(self):
        LOG.append(("hideturtle", None))


class FakeScreen:
    def bgcolor(self, colour):
        LOG.append(("bgcolor", colour))

    def mainloop(self):
        LOG.append(("mainloop", None))


fake_turtle = types.ModuleType("turtle")
fake_turtle.Turtle = FakeTurtle
fake_turtle.Screen = FakeScreen
sys.modules["turtle"] = fake_turtle

import _colour_check  # noqa: E402  (must come after the stub is installed)

forwards = [entry for entry in LOG if entry[0] == "forward"]
rights = [entry for entry in LOG if entry[0] == "right"]

print("pencolor:", [v for k, v in LOG if k == "pencolor"])
print("bgcolor :", [v for k, v in LOG if k == "bgcolor"])
print("forward calls:", len(forwards))
print("right calls  :", len(rights))
print("first forward/right:", forwards[0], rights[0])
print("last forward/right :", forwards[-1], rights[-1])
print("ended with mainloop:", LOG[-1][0] == "mainloop")
assert forwards and rights, "loop never executed"
assert len(forwards) == 210, len(forwards)
assert forwards[-1][1] == 627, forwards[-1][1]
print("VERIFY_OK")
