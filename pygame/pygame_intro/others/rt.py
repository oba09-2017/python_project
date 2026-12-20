import pygame
import random

pygame.init()

WIDTH, HEIGHT = 550, 600   # extra space for menu
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tic Tac Toe")

WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)

font = pygame.font.SysFont(None, 30)

cell_size = 150
padding = 25
offset_y = 50  # space for menu

board = [["" for _ in range(3)] for _ in range(3)]
current_player = "X"
game_over = False

mode = "pvp"  # "pvp" or "ai"


# ---------------- DRAW ----------------
def draw_menu():
    pygame.draw.rect(win, GRAY, (0, 0, WIDTH, 50))

    pvp_text = font.render("Player vs Player", True, BLACK)
    ai_text = font.render("Player vs AI", True, BLACK)

    win.blit(pvp_text, (50, 10))
    win.blit(ai_text, (300, 10))


def draw_grid():
    for row in range(3):
        for col in range(3):
            x = padding + col * (cell_size + padding)
            y = offset_y + padding + row * (cell_size + padding)
            pygame.draw.rect(win, WHITE, (x, y, cell_size, cell_size))


def draw_marks():
    for row in range(3):
        for col in range(3):
            x = padding + col * (cell_size + padding)
            y = offset_y + padding + row * (cell_size + padding)

            if board[row][col] == "X":
                pygame.draw.line(win, RED, (x+20, y+20), (x+130, y+130), 5)
                pygame.draw.line(win, RED, (x+130, y+20), (x+20, y+130), 5)

            elif board[row][col] == "O":
                pygame.draw.circle(win, GREEN, (x+75, y+75), 55, 5)


# ---------------- LOGIC ----------------
def check_winner(b):
    for i in range(3):
        if b[i][0] == b[i][1] == b[i][2] != "":
            return b[i][0]
        if b[0][i] == b[1][i] == b[2][i] != "":
            return b[0][i]

    if b[0][0] == b[1][1] == b[2][2] != "":
        return b[0][0]
    if b[0][2] == b[1][1] == b[2][0] != "":
        return b[0][2]

    return None


def is_draw(b):
    for row in b:
        if "" in row:
            return False
    return True


# ---------------- AI ----------------
def random_move():
    empty = [(r, c) for r in range(3) for c in range(3) if board[r][c] == ""]
    return random.choice(empty)


# ---------------- RESET ----------------
def reset_game():
    global board, current_player, game_over
    board = [["" for _ in range(3)] for _ in range(3)]
    current_player = "X"
    game_over = False


# ---------------- GAME LOOP ----------------
run = True

while run:
    pygame.time.delay(100)
    win.fill(BLACK)

    draw_menu()
    draw_grid()
    draw_marks()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                reset_game()

        if event.type == pygame.MOUSEBUTTONUP:
            mx, my = pygame.mouse.get_pos()

            # ---- MENU CLICKS ----
            if my <= 50:
                if 50 <= mx <= 200:
                    mode = "pvp"
                    reset_game()
                elif 300 <= mx <= 450:
                    mode = "ai"
                    reset_game()

            # ---- GAME CLICKS ----
            elif not game_over:
                for row in range(3):
                    for col in range(3):
                        x = padding + col * (cell_size + padding)
                        y = offset_y + padding + row * (cell_size + padding)

                        rect = pygame.Rect(x, y, cell_size, cell_size)

                        if rect.collidepoint((mx, my)) and board[row][col] == "":
                            board[row][col] = current_player

                            if mode == "pvp":
                                current_player = "O" if current_player == "X" else "X"

                            elif mode == "ai":
                                if not check_winner(board) and not is_draw(board):
                                    r, c = random_move()
                                    board[r][c] = "O"

    if check_winner(board) or is_draw(board):
        game_over = True

    pygame.display.update()

pygame.quit()