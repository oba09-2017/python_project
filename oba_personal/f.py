import pygame

# Initialize pygame
pygame.init()

# Setup display
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Parachute Game")
font = pygame.font.SysFont("Arial", 30)

# Game State
lives = 6  # How many parachute lines to show
running = True

def draw_game_elements(lives):
    screen.fill((255, 255, 255)) # White background
    
    # Draw simple "parachute" lines representing lives
    for i in range(lives):
        # Draw lines representing the parachute canopy
        pygame.draw.line(screen, (0, 0, 0), (100 + i*30, 100), (150, 50), 3)
    
    # Draw the person
    pygame.draw.circle(screen, (0, 0, 255), (150, 150), 20)
    pygame.draw.line(screen, (0, 0, 0), (150, 170), (150, 250), 3)
    
    # Display instructions
    text = font.render(f"Lives remaining: {lives}. Press any key to 'cut' a line.", True, (0, 0, 0))
    screen.blit(text, (20, 350))

# Main loop
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        # When a key is pressed, remove a line
        if event.type == pygame.KEYDOWN:
            if lives > 0:
                lives -= 1

    draw_game_elements(lives)
    pygame.display.flip()

pygame.quit()