# created by Anthony Long 5/21/2024
import pygame
import sys

pygame.init()

# --- Menu Options ---
DIFFICULTIES = [("Easy", 3, 3), ("Normal", 6, 6), ("Hard", 10, 10)]

# Colors
MAGENTA = (255,0,200)
WHITE = (255,255,255)
BLACK = (0,0,0)
CYAN = (0,255,255)
PINK = (255,105,180)
GREEN = (0,255,0)
GRAY = (136,136,136)
YELLOW = (249,200,14)
DARK = (30,30,30)

THEMES = [
    ("Dark", GRAY, WHITE, YELLOW),
    ("Neon", BLACK, CYAN, MAGENTA),
    ("Retro", DARK, PINK, GREEN),
]
COURTS = [("Small", 600, 300), ("Medium", 800, 400), ("Large", 1000, 600)]

# --- Menu State ---
menu_state = 0  # 0: Difficulty, 1: Theme, 2: Court, 3: Start
selected = [0, 0, 1]  # Default: Normal, Classic, Medium

font = pygame.font.SysFont("Arial", 36)
small_font = pygame.font.SysFont("Arial", 24)

def draw_menu():
    screen.fill((30,30,30))
    titles = ["Select Difficulty", "Select Theme", "Select Court Size", "Press ENTER to Start!"]
    options = [DIFFICULTIES, THEMES, COURTS]
    y = 80
    title = font.render(titles[menu_state], True, (255,255,255))
    screen.blit(title, (WIDTH//2 - title.get_width()//2, 30))
    if menu_state < 3:
        for i, opt in enumerate(options[menu_state]):
            color = (255,255,0) if i == selected[menu_state] else (200,200,200)
            text = small_font.render(opt[0], True, color)
            screen.blit(text, (WIDTH//2 - text.get_width()//2, y))
            y += 50
    else:
        info = small_font.render("ENTER to play, ESC to quit", True, (200,200,200))
        screen.blit(info, (WIDTH//2 - info.get_width()//2, y+30))
    pygame.display.flip()

# --- Menu Loop ---
WIDTH, HEIGHT = COURTS[selected[2]][1], COURTS[selected[2]][2]
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pong")

while True:
    draw_menu()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            if menu_state < 3:
                if event.key == pygame.K_UP:
                    selected[menu_state] = (selected[menu_state] - 1) % len([DIFFICULTIES, THEMES, COURTS][menu_state])
                elif event.key == pygame.K_DOWN:
                    selected[menu_state] = (selected[menu_state] + 1) % len([DIFFICULTIES, THEMES, COURTS][menu_state])
                elif event.key == pygame.K_RETURN:
                    if menu_state == 2:
                        # Update window size if court size changed
                        WIDTH, HEIGHT = COURTS[selected[2]][1], COURTS[selected[2]][2]
                        screen = pygame.display.set_mode((WIDTH, HEIGHT))
                    menu_state += 1
            else:
                if event.key == pygame.K_RETURN:
                    break
                elif event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
    if menu_state == 3 and pygame.key.get_pressed()[pygame.K_RETURN]:
        break

# --- Apply Menu Choices ---
# Difficulty
left_paddle_speed = 8
ai_speed_right = 4
ai_speed_left = 20  # You can separate if you want

# Theme
BG_COLOR, PADDLE_COLOR, BALL_COLOR = THEMES[selected[1]][1:]

# Court
WIDTH, HEIGHT = COURTS[selected[2]][1], COURTS[selected[2]][2]
screen = pygame.display.set_mode((WIDTH, HEIGHT))

# --- Rest of your Pong code, using the above variables ---
# Paddle properties
paddle_width = 12
paddle_height = 80
paddle_margin = 10
left_paddle_y = (HEIGHT - paddle_height) // 2
right_paddle_y = (HEIGHT - paddle_height) // 2

# Ball properties
ball_radius = 10
ball_x = WIDTH // 2
ball_y = HEIGHT // 2
ball_speed_x = 8
ball_speed_y = 8

clock = pygame.time.Clock()

# Scoring system
player_score = 0
ai_score = 0
font = pygame.font.SysFont("Arial", 36)

def draw():
    screen.fill(BG_COLOR)
    # Middle dashed line
    for i in range(0, HEIGHT, 16):
        pygame.draw.line(screen, (136,136,136), (WIDTH//2, i), (WIDTH//2, i+8), 2)
    # Left paddle (player)
    pygame.draw.rect(screen, PADDLE_COLOR, (paddle_margin, left_paddle_y, paddle_width, paddle_height))
    # Right paddle (AI)
    pygame.draw.rect(screen, PADDLE_COLOR, (WIDTH-paddle_margin-paddle_width, right_paddle_y, paddle_width, paddle_height))
    # Ball
    pygame.draw.circle(screen, BALL_COLOR, (ball_x, ball_y), ball_radius)
    # Scores
    player_text = font.render(f"YOUR SCORE: {player_score}", True, PADDLE_COLOR)
    ai_text = font.render(f"AI SCORE: {ai_score}", True, PADDLE_COLOR)
    screen.blit(player_text, (WIDTH//4 - player_text.get_width()//2, 20))
    screen.blit(ai_text, (3*WIDTH//4 - ai_text.get_width()//2, 20))
    pygame.display.flip()

def reset_ball(scored_by=None):
    global ball_x, ball_y, ball_speed_x, ball_speed_y, player_score, ai_score
    ball_x = WIDTH // 2
    ball_y = HEIGHT // 2
    ball_speed_x = 5 if pygame.time.get_ticks() % 2 == 0 else -5
    ball_speed_y = 3 if pygame.time.get_ticks() % 2 == 0 else -3
    if scored_by == "player":
        player_score += 1
    elif scored_by == "ai":
        ai_score += 1

# Paddle movement variables
move_up = False
move_down = False
left_paddle_ai = False  # Toggle for AI control of left paddle

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        # Keyboard events
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                move_up = True
            elif event.key == pygame.K_DOWN:
                move_down = True
            elif event.key == pygame.K_a:
                left_paddle_ai = not left_paddle_ai  # Toggle AI control
        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_UP:
                move_up = False
            elif event.key == pygame.K_DOWN:
                move_down = False

    # Player paddle controlled by keyboard or AI
    if left_paddle_ai:
        ai_center2 = left_paddle_y + paddle_height // 2
        if ai_center2 < ball_y - 10:
            left_paddle_y += ai_speed_left
        elif ai_center2 > ball_y + 10:
            left_paddle_y -= ai_speed_left
    else:
        if move_up:
            left_paddle_y -= left_paddle_speed
        if move_down:
            left_paddle_y += left_paddle_speed

    left_paddle_y = max(0, min(HEIGHT - paddle_height, left_paddle_y))

    # Ball movement
    ball_x += ball_speed_x
    ball_y += ball_speed_y

    # Ball collision with walls
    if ball_y - ball_radius < 0 or ball_y + ball_radius > HEIGHT:
        ball_speed_y = -ball_speed_y

    # Ball collision with left paddle
    if (ball_x - ball_radius < paddle_margin + paddle_width and
        left_paddle_y < ball_y < left_paddle_y + paddle_height):
        ball_speed_x = -ball_speed_x
        ball_speed_y += int((pygame.time.get_ticks() % 2) * 2 - 1)

    # Ball collision with right paddle
    if (ball_x + ball_radius > WIDTH - paddle_margin - paddle_width and
        right_paddle_y < ball_y < right_paddle_y + paddle_height):
        ball_speed_x = -ball_speed_x
        ball_speed_y += int((pygame.time.get_ticks() % 2) * 2 - 1)

    # Ball out of bounds (reset and score)
    if ball_x < 0:
        reset_ball(scored_by="ai")
    elif ball_x > WIDTH:
        reset_ball(scored_by="player")

    # AI paddle movement
    ai_center = right_paddle_y + paddle_height // 2
    if ai_center < ball_y - 10:
        right_paddle_y += ai_speed_right
    elif ai_center > ball_y + 10:
        right_paddle_y -= ai_speed_right
    right_paddle_y = max(0, min(HEIGHT - paddle_height, right_paddle_y))

    draw()
    clock.tick(60)
