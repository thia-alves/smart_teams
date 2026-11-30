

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

#3 enemies
enemies = []

for i in range(3):
    enemy_x = random.randint(20, WIDTH - 20)
    enemy_y = random.randint(20, HEIGHT - 20)

    enemies.append([enemy_x, enemy_y])

# Health and score
health = 100                          # Player starting health
max_health = 100                      # Maximum health
score = 0                             # Starting score
font = pygame.font.SysFont(None, 30)  # Font for text

# Invulnerability
last_hit = -1000                      # Last hit time
invulnerable_time = 1000              # 1 second

# Game clock
clock = pygame.time.Clock()
running = True

# Countdown
for i in range(3, 0, -1):                         # Count 3, 2, 1
    screen.fill(GREEN)                            # Clear screen
    pygame.draw.circle(screen, RED, (x, y), radius)  # Show player

    for enemy in enemies:                         # Show enemies
        pygame.draw.circle(screen, BLUE, (int(enemy[0]), int(enemy[1])), enemy_radius)

    text = font.render(str(i), True, BLUE)         # Countdown number
    screen.blit(text, (400, 300))                 # Show countdown
    pygame.display.flip()                         # Update screen
    pygame.time.wait(1000)                        # Wait 1 second

# Main game loop
while running:
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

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

    current_time = pygame.time.get_ticks()  # Current time

    # Draw the circle
    if current_time - last_hit >= invulnerable_time:  # Normal player
        pygame.draw.circle(screen, RED, (x, y), radius)
    else:
        if (current_time // 100) % 2 == 0:  # Blink player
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
            if current_time - last_hit >= invulnerable_time:  # Check invulnerability
                health -= 10             # Lose 10 HP
                last_hit = current_time  # Save hit time

                if health <= 0:          # Check health
                    print("GAME OVER!")
                    running = False

    # Scoreboard
    score += 1 / 60                   # Increase score every second
    score_text = font.render("Score: " + str(int(score)), True, (255, 255, 255))  # Score text
    screen.blit(score_text, (10, 10)) # Show score on screen

    # Health bar
    pygame.draw.rect(screen, RED, (10, 45, 200, 20))  # Red background
    pygame.draw.rect(screen, GREEN, (10, 45, 200 * max(0, health) / max_health, 20))  # Green health bar
    health_text = font.render("Health: " + str(max(0, health)), True, (255, 255, 255))  # Health text
    screen.blit(health_text, (220, 45))  # Show health on screen

    # Update the display
    pygame.display.flip()

    # Limit the game to 60 FPS
    clock.tick(60)

# Quit Pygame
pygame.quit()
