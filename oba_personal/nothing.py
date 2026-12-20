import random
from typing import TYPE_CHECKING
import pygame
from pgzero.builtins import Rect, keyboard

# Window dimensions
WIDTH = 600
HEIGHT = 500
TITLE = "Pygame Zero Coin Collector"

# Linter-only declarations (Ignored at runtime, satisfies editor checks)
if TYPE_CHECKING:
  from pgzero.screen import Screen

  screen: Screen

# Game state variables
score = 0
game_over = False

# Game Objects using Pygame's Rect
player = Rect(WIDTH // 2 - 20, HEIGHT // 2 - 20, 40, 40)
coin = Rect(100, 100, 24, 24)
enemy = Rect(500, 400, 35, 35)
enemy_vel = [3.5, 3.5]


def reset_coin():
  """Place the coin at a random position inside the screen."""
  coin.x = random.randint(20, WIDTH - 44)
  coin.y = random.randint(20, HEIGHT - 44)


def draw():
  """Pygame Zero calls this automatically every frame."""
  screen.fill((25, 28, 38))  # Dark slate background

  if game_over:
    screen.draw.text(
        "GAME OVER!",
        center=(WIDTH // 2, HEIGHT // 2 - 40),
        fontsize=60,
        color="red",
    )
    screen.draw.text(
        f"Final Score: {score}",
        center=(WIDTH // 2, HEIGHT // 2 + 15),
        fontsize=36,
        color="white",
    )
    screen.draw.text(
        "Press SPACE to play again",
        center=(WIDTH // 2, HEIGHT // 2 + 65),
        fontsize=26,
        color="yellow",
    )
    return

  # Draw Player (Cyan), Coin (Gold), and Enemy (Red)
  screen.draw.filled_rect(player, (0, 220, 255))
  screen.draw.filled_rect(coin, (255, 215, 0))
  screen.draw.filled_rect(enemy, (255, 65, 65))

  # Draw Score HUD
  screen.draw.text(f"Score: {score}", (15, 15), fontsize=30, color="white")


def update():
  """Pygame Zero calls this automatically 60 times per second."""
  global score, game_over, enemy_vel

  if game_over:
    if keyboard.space:
      score = 0
      game_over = False
      player.center = (WIDTH // 2, HEIGHT // 2)
      enemy.topleft = (50, 50)
      enemy_vel = [3.5, 3.5]
      reset_coin()
    return

  # 1. Player Movement
  speed = 5
  if keyboard.left or keyboard.a:
    player.x -= speed
  if keyboard.right or keyboard.d:
    player.x += speed
  if keyboard.up or keyboard.w:
    player.y -= speed
  if keyboard.down or keyboard.s:
    player.y += speed

  # Clamp inside boundaries
  player.clamp_ip(Rect(0, 0, WIDTH, HEIGHT))

  # 2. Enemy Bouncing Logic
  enemy.x += enemy_vel[0]
  enemy.y += enemy_vel[1]

  if enemy.left <= 0 or enemy.right >= WIDTH:
    enemy_vel[0] = -enemy_vel[0]
  if enemy.top <= 0 or enemy.bottom >= HEIGHT:
    enemy_vel[1] = -enemy_vel[1]

  # 3. Collision Detection
  if player.colliderect(coin):
    score += 1
    reset_coin()
    if score % 3 == 0:
      enemy_vel[0] *= 1.1
      enemy_vel[1] *= 1.1

  if player.colliderect(enemy):
    game_over = True


# Initialize the first coin position
reset_coin()