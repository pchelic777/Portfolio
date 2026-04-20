import pygame
import random
import sys

pygame.init()

# ⚙️ НАСТРОЙКИ
WIDTH, HEIGHT = 800, 400
FPS = 30

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Dino Game")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)
big_font = pygame.font.SysFont(None, 64)

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (180, 255, 180)

# 🎮 СОСТОЯНИЯ ИГРЫ
MENU = "menu"
PLAYING = "playing"
GAME_OVER = "game_over"
state = MENU

# 🔄 СБРОС ИГРЫ
def reset_game():
    return {
        "dino_y": 260,
        "dino_vel": 0,
        "jump": False,
        "obs_x": WIDTH,
        "obs_type": random.randint(1, 3),
        "speed": 6,
        "obs_speed": 6,
        "score": 0,
        "time_score": 0,
        "jumps": 0,
        "frame_count": 0
    }

game = reset_game()

# 🦖 ДИНОЗАВР
dino_x = 50
dino_w, dino_h = 40, 40
gravity = 1

# ⛔ ПРЕПЯТСТВИЯ
def get_obstacle(t, x):
    if t == 1:
        return pygame.Rect(x, 280, 20, 30)
    elif t == 2:
        return pygame.Rect(x, 260, 30, 50)
    else:
        return pygame.Rect(x, 230, 30, 30)

def obstacle_speed(t, base):
    if t == 1:
        return base + 2
    elif t == 2:
        return base - 1
    return base

# 🧭 МЕНЮ
def draw_menu():
    screen.fill(WHITE)
    title = big_font.render("DINO GAME", True, BLACK)
    start = font.render("Press ENTER to Start", True, BLACK)
    quit_game = font.render("Press ESC to Quit", True, BLACK)

    screen.blit(title, (260, 80))
    screen.blit(start, (280, 180))
    screen.blit(quit_game, (290, 220))

# ❌ GAME OVER
def draw_game_over():
    screen.fill(WHITE)
    text1 = big_font.render("GAME OVER", True, BLACK)
    text2 = font.render("R - Restart", True, BLACK)
    text3 = font.render("M - Menu", True, BLACK)

    screen.blit(text1, (240, 120))
    screen.blit(text2, (330, 200))
    screen.blit(text3, (340, 230))

running = True
while running:
    clock.tick(FPS)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            # МЕНЮ
            if state == MENU:
                if event.key == pygame.K_RETURN:
                    game = reset_game()
                    state = PLAYING
                if event.key == pygame.K_ESCAPE:
                    running = False

            # GAME OVER
            elif state == GAME_OVER:
                if event.key == pygame.K_r:
                    game = reset_game()
                    state = PLAYING
                if event.key == pygame.K_m:
                    state = MENU

            # ИГРА
            elif state == PLAYING:
                if event.key == pygame.K_SPACE and not game["jump"]:
                    game["dino_vel"] = -15
                    game["jump"] = True
                    game["jumps"] += 1

    # 🎮 ЛОГИКА ИГРЫ
    if state == PLAYING:
        screen.fill(GREEN if game["score"] >= 100 else WHITE)

        game["frame_count"] += 1
        if game["frame_count"] % FPS == 0:
            game["score"] += 1
            game["time_score"] += 1

        game["dino_vel"] += gravity
        game["dino_y"] += game["dino_vel"]
        if game["dino_y"] >= 260:
            game["dino_y"] = 260
            game["jump"] = False

        game["obs_speed"] = obstacle_speed(game["obs_type"], game["speed"])
        game["obs_x"] -= game["obs_speed"]

        if game["obs_x"] < -60:
            game["obs_x"] = WIDTH
            game["obs_type"] = random.randint(1, 3)
            game["score"] += 1

            if game["score"] % 5 == 0:
                game["speed"] += 0.5
            game["speed"] = min(game["speed"], 15)

        dino_rect = pygame.Rect(dino_x, game["dino_y"], dino_w, dino_h)
        obs_rect = get_obstacle(game["obs_type"], game["obs_x"])

        if dino_rect.colliderect(obs_rect):
            state = GAME_OVER

        pygame.draw.rect(screen, BLACK, dino_rect)
        pygame.draw.rect(screen, BLACK, obs_rect)

        screen.blit(font.render(f"Score: {game['score']}", True, BLACK), (10, 10))
        screen.blit(font.render(f"Jumps: {game['jumps']}", True, BLACK), (10, 40))
        screen.blit(font.render(f"Speed: {round(game['speed'],1)}", True, BLACK), (10, 70))

    elif state == MENU:
        draw_menu()

    elif state == GAME_OVER:
        draw_game_over()

    pygame.display.update()

pygame.quit()
sys.exit()
