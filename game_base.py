
import pygame
import random
import math

# Initialise Pygame
pygame.init()

# Set up the window
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("WASD Circle Movement")

# Colours (RGB)
GREEN = (0, 180, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

# Circle settings
x = WIDTH // 2
y = HEIGHT // 2
radius = 25
speed = 5

#making enimies
#settings
enemy_radius = 20
enemy_speed = 2

# XP and Level settings
level = 1
xp = 0
xp_needed = 100
xp_per_kill = 10

# XP bar settings
bar_x = 200
bar_y = 560
bar_width = 400
bar_height = 20

font = pygame.font.SysFont(None, 30)

#3 enemies
enemies = []

for i in range(3):
    enemy_x = random.randint(20, WIDTH - 20)
    enemy_y = random.randint(20, HEIGHT - 20)

    enemies.append([enemy_x, enemy_y])


# NEW - Menu settings
game_state = "menu"

button = pygame.Rect(300, 300, 200, 60)
title_font = pygame.font.SysFont(None, 60)


# NEW - Reset game
def reset_game():
    global x, y, level, xp, xp_needed, enemies

    x = WIDTH // 2
    y = HEIGHT // 2

    level = 1
    xp = 0
    xp_needed = 100

    enemies = []

    for i in range(3):
        enemy_x = random.randint(20, WIDTH - 20)
        enemy_y = random.randint(20, HEIGHT - 20)

        enemies.append([enemy_x, enemy_y])


# NEW - Draw menu button
def draw_button(text):
    pygame.draw.rect(screen, BLUE, button)
    pygame.draw.rect(screen, (255, 255, 255), button, 2)

    button_text = font.render(text, True, (255, 255, 255))
    text_rect = button_text.get_rect(center=button.center)

    screen.blit(button_text, text_rect)


# Game clock
clock = pygame.time.Clock()
running = True

# Main game loop
while running:
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # NEW - Menu button clicks
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1 and button.collidepoint(event.pos):

                if game_state == "menu" or game_state == "game_over":
                    reset_game()
                    game_state = "playing"

        # Press SPACE to kill nearest enemy
        if game_state == "playing":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and enemies:

                    nearest = min(
                        enemies,
                        key=lambda e: math.hypot(x - e[0], y - e[1])
                    )

                    enemies.remove(nearest)

                    # Give XP
                    xp += xp_per_kill

                    # Check for level up
                    if xp >= xp_needed:
                        xp -= xp_needed
                        level += 1
                        xp_needed += 50

                        print("LEVEL UP!", level)

    # NEW - Main menu
    if game_state == "menu":
        screen.fill(GREEN)

        title = title_font.render("CIRCLE GAME", True, (255, 255, 255))
        title_rect = title.get_rect(center=(WIDTH // 2, 200))
        screen.blit(title, title_rect)

        draw_button("PLAY GAME")

    # NEW - Game over menu
    elif game_state == "game_over":
        screen.fill(GREEN)

        title = title_font.render("GAME OVER!", True, RED)
        title_rect = title.get_rect(center=(WIDTH // 2, 200))
        screen.blit(title, title_rect)

        draw_button("PLAY AGAIN")

    # NEW - Only run the game while playing
    elif game_state == "playing":

        # Get keyboard input
        keys = pygame.key.get_pressed()

        if keys[pygame.K_w]:
            y -= speed  # Move up
        if keys[pygame.K_s]:
            y += speed  # Move down
        if keys[pygame.K_a]:
            x -= speed  # Move left
        if keys[pygame.K_d]:
            x += speed  # Move right

        # Keep the circle inside the window
        x = max(radius, min(WIDTH - radius, x))
        y = max(radius, min(HEIGHT - radius, y))

        # Draw the background
        screen.fill(GREEN)

        # Draw the circle
        pygame.draw.circle(screen, RED, (x, y), radius)

        #Enemy moving and stuff
        for enemy in enemies:
            dx = x - enemy[0]
            dy = y - enemy[1]
            distance = math.sqrt(dx**2 + dy**2)

            if distance > 0:
                enemy[0] += (dx / distance) * enemy_speed
                enemy[1] += (dy / distance) * enemy_speed

            #circle for enimes
            pygame.draw.circle(
                screen,
                BLUE,
                (int(enemy[0]), int(enemy[1])),
                enemy_radius
            )
            #attacking
            if distance < radius + enemy_radius:
                print("GAME OVER!")
                game_state = "game_over"

        # Calculate XP bar progress
        xp_percentage = xp / xp_needed

        # Draw empty bar
        pygame.draw.rect(screen, (0, 0, 0),
                         (bar_x, bar_y, bar_width, bar_height))

        # Draw filled XP bar
        pygame.draw.rect(screen, (255, 255, 0),
                         (bar_x, bar_y, bar_width * xp_percentage, bar_height))

        # Display level and XP
        level_text = font.render(
            f"Level {level} - XP: {xp}/{xp_needed}",
            True,
            (255, 255, 255)
        )

        screen.blit(level_text, (bar_x, bar_y - 30))

    # Update the display
    pygame.display.flip()

    # Limit the game to 60 FPS
    clock.tick(60)

# Quit Pygame
pygame.quit()
