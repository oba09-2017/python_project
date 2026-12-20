import pygame
import random
import sys

pygame.init()

# --- Screen ---
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Shooter")

# --- Clock ---
clock = pygame.time.Clock()
FPS = 60

# --- Colors ---
WHITE = (255, 255, 255)
BLUE = (50, 150, 255)
RED = (255, 50, 50)
GREEN = (50, 255, 50)
BLACK = (0, 0, 0)

# --- Font ---
font = pygame.font.SysFont(None, 36)

# --- Player ---
player = pygame.Rect(WIDTH // 2 - 25, HEIGHT - 70, 50, 50)
player_speed = 6

# --- Bullets ---
bullets = []
bullet_speed = 8

# --- Enemies ---
enemies = []
enemy_speed = 3
spawn_timer = 0

# --- Game state ---
score = 0
game_over = False

# --- Game Loop ---
running = True
while running:
    clock.tick(FPS)
    screen.fill(BLACK)

    # --- Events ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN and not game_over:
            if event.key == pygame.K_SPACE:
                bullets.append(pygame.Rect(player.centerx - 5, player.y, 10, 20))

        if event.type == pygame.KEYDOWN and game_over:
            if event.key == pygame.K_r:
                # Reset game
                bullets.clear()
                enemies.clear()
                score = 0
                enemy_speed = 3
                game_over = False
                player.x = WIDTH // 2 - 25

    keys = pygame.key.get_pressed()

    if not game_over:
        # --- Player movement ---
        if keys[pygame.K_LEFT] and player.left > 0:
            player.x -= player_speed
        if keys[pygame.K_RIGHT] and player.right < WIDTH:
            player.x += player_speed

        # --- Spawn enemies ---
        spawn_timer += 1
        if spawn_timer > 40:
            spawn_timer = 0
            enemies.append(
                pygame.Rect(random.randint(0, WIDTH - 40), -40, 40, 40)
            )

        # --- Move bullets ---
        for bullet in bullets[:]:
            bullet.y -= bullet_speed
            if bullet.bottom < 0:
                bullets.remove(bullet)

        # --- Move enemies ---
        for enemy in enemies[:]:
            enemy.y += enemy_speed
            if enemy.top > HEIGHT:
                game_over = True

        # --- Bullet collision ---
        for enemy in enemies[:]:
            for bullet in bullets[:]:
                if enemy.colliderect(bullet):
                    enemies.remove(enemy)
                    bullets.remove(bullet)
                    score += 1
                    if score % 5 == 0:
                        enemy_speed += 0.5
                    break

        # --- Player collision ---
        for enemy in enemies:
            if enemy.colliderect(player):
                game_over = True

    # --- Draw ---
    pygame.draw.rect(screen, BLUE, player)

    for bullet in bullets:
        pygame.draw.rect(screen, GREEN, bullet)

    for enemy in enemies:
        pygame.draw.rect(screen, RED, enemy)

    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))

    if game_over:
        over_text = font.render("GAME OVER - Press R to Restart", True, RED)
        screen.blit(over_text, (WIDTH // 2 - 170, HEIGHT // 2))

    pygame.display.flip()

pygame.quit()
sys.exit()
