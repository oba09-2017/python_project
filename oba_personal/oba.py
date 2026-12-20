import arcade

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

class MyGame(arcade.Window):
    
    def __init__(self):
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, "Hello window")
        
    def on_draw(self):
        
        self.clear()
        arcade.draw_text("Hello Arcade!", 300, 300, arcade.color.WHITE, 20)

if __name__ == "__main__":
    game = MyGame()
    arcade.run()