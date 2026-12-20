import math
import pyglet
from pyglet.gl import *
from pyglet.window import key

TICKS_PER_SEC = 60
WALK_SPEED = 5
FLY_SPEED = 15
GRAVITY = 20.0
JUMP_SPEED = 8.5
PLAYER_HEIGHT = 1.6

# Block types
GRASS = (1, 0, 0)
DIRT = (0.5, 0.25, 0)
STONE = (0.5, 0.5, 0.5)

class Model:
    def __init__(self):
        self.world = {}
        self.batch = pyglet.graphics.Batch()
        self._generate_world()

    def _generate_world(self):
        # Generate 16x16 ground layer
        n = 16
        for x in range(-n, n):
            for z in range(-n, n):
                self.add_block((x, -1, z), GRASS)
                self.add_block((x, -2, z), DIRT)
                self.add_block((x, -3, z), STONE)

    def add_block(self, position, color):
        if position not in self.world:
            self.world[position] = color

    def remove_block(self, position):
        if position in self.world:
            del self.world[position]

class Player:
    def __init__(self, position=(0, 0, 0), rotation=(0, 0)):
        self.position = list(position)
        self.rotation = list(rotation)

class Window(pyglet.window.Window):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.exclusive = False
        self.player = Player((0, 2, 0))
        self.model = Model()
        self.keys = key.KeyStateHandler()
        self.push_handlers(self.keys)
        pyglet.clock.schedule_interval(self.update, 1.0 / TICKS_PER_SEC)

    def set_exclusive_mouse(self, exclusive):
        super().set_exclusive_mouse(exclusive)
        self.exclusive = exclusive

    def on_mouse_press(self, x, y, button, modifiers):
        if not self.exclusive:
            self.set_exclusive_mouse(True)
            return
        
        # Simple Raycast forward from camera
        x, y, z = self.player.position
        dx = math.sin(math.radians(self.player.rotation[0])) * math.cos(math.radians(self.player.rotation[1]))
        dy = math.sin(math.radians(self.player.rotation[1]))
        dz = -math.cos(math.radians(self.player.rotation[0])) * math.cos(math.radians(self.player.rotation[1]))

        # Ray step to hit blocks up to 5 units away
        for step in range(1, 10):
            target = (round(x + dx * step * 0.5), round(y + dy * step * 0.5), round(z + dz * step * 0.5))
            if target in self.model.world:
                if button == pyglet.window.mouse.LEFT:
                    self.model.remove_block(target)
                    break
                elif button == pyglet.window.mouse.RIGHT:
                    # Place on previous step position
                    prev = (round(x + dx * (step - 1) * 0.5), round(y + dy * (step - 1) * 0.5), round(z + dz * (step - 1) * 0.5))
                    self.model.add_block(prev, DIRT)
                    break

    def on_mouse_motion(self, x, y, dx, dy):
        if self.exclusive:
            m = 0.15
            self.player.rotation[0] += dx * m
            self.player.rotation[1] += dy * m
            self.player.rotation[1] = max(-90, min(90, self.player.rotation[1]))

    def update(self, dt):
        speed = WALK_SPEED * dt
        rot_x = math.radians(self.player.rotation[0])
        
        dx = math.sin(rot_x) * speed
        dz = math.cos(rot_x) * speed

        if self.keys[key.W]:
            self.player.position[0] += dx
            self.player.position[2] -= dz
        if self.keys[key.S]:
            self.player.position[0] -= dx
            self.player.position[2] += dz
        if self.keys[key.A]:
            self.player.position[0] -= dz
            self.player.position[2] -= dx
        if self.keys[key.D]:
            self.player.position[0] += dz
            self.player.position[2] += dx
        if self.keys[key.SPACE]:
            self.player.position[1] += speed
        if self.keys[key.LSHIFT]:
            self.player.position[1] -= speed

    def on_draw(self):
        self.clear()
        
        # Set up 3D Perspective Projection
        glMatrixMode(GL_PROJECTION)
        glLoadIdentity()
        gluPerspective(65.0, self.width / float(self.height), 0.1, 60.0)
        
        glMatrixMode(GL_MODELVIEW)
        glLoadIdentity()
        
        # Apply camera rotations and movement
        glRotatef(self.player.rotation[1], 1, 0, 0)
        glRotatef(self.player.rotation[0], 0, 1, 0)
        glTranslatef(-self.player.position[0], -self.player.position[1], -self.player.position[2])
        
        # Enable 3D Depth
        glEnable(GL_DEPTH_TEST)
        
        # Draw all blocks manually using OpenGL Cubes
        for (x, y, z), color in self.model.world.items():
            self.draw_cube((x, y, z), color)

    def draw_cube(self, pos, color):
        x, y, z = pos
        s = 0.5  # Half-size
        
        glColor3f(*color)
        glBegin(GL_QUADS)
        
        # Top
        glVertex3f(x-s, y+s, z-s); glVertex3f(x-s, y+s, z+s)
        glVertex3f(x+s, y+s, z+s); glVertex3f(x+s, y+s, z-s)
        # Bottom
        glVertex3f(x-s, y-s, z-s); glVertex3f(x+s, y-s, z-s)
        glVertex3f(x+s, y-s, z+s); glVertex3f(x-s, y-s, z+s)
        # Front / Back / Left / Right
        glVertex3f(x-s, y-s, z+s); glVertex3f(x+s, y-s, z+s)
        glVertex3f(x+s, y+s, z+s); glVertex3f(x-s, y+s, z+s)
        glVertex3f(x-s, y-s, z-s); glVertex3f(x-s, y+s, z-s)
        glVertex3f(x+s, y+s, z-s); glVertex3f(x+s, y-s, z-s)
        glVertex3f(x-s, y-s, z-s); glVertex3f(x-s, y-s, z+s)
        glVertex3f(x-s, y+s, z+s); glVertex3f(x-s, y+s, z-s)
        glVertex3f(x+s, y-s, z-s); glVertex3f(x+s, y+s, z-s)
        glVertex3f(x+s, y+s, z+s); glVertex3f(x+s, y-s, z+s)
        
        glEnd()

if __name__ == '__main__':
    window = Window(width=800, height=600, caption='Pyglet Minecraft', resizable=True)
    glEnable(GL_CULL_FACE)
    pyglet.app.run()