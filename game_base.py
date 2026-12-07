
import pygame
import random
import math

# Initialise Pygame
pygame.init()

# Set up the window
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("WASD Circle Movement")

# Load background image
background = pygame.image.load("Background.png").convert()
background = pygame.transform.scale(background, (WIDTH, HEIGHT))

# Load player image
player = pygame.image.load("NotDave.png").convert_alpha()
player = pygame.transform.scale(player, (50, 50))

# Colours (RGB)
GREEN = (0, 180, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

# Circle settings
x = WIDTH // 2
y = HEIGHT // 2
radius = 25
speed = 5

WEAPONS = {
    1: {
        "name": "GUN", "damage": 25, "speed": 12,
        "cooldown": 240,"pellets": 1, "spread": 0.03, "radius": 5,
        "colour": RED
    }
}
selected_weapon = 1
bullets = []
last_shot = 0

def shoot_weapon(mx, my):
    global last_shot

    weapon = WEAPONS[selected_weapon]

    current_time = pygame.time.get_ticks()

    if current_time - last_shot < weapon["cooldown"]:
        return
    
    #towards mouse
    dx = mx - x
    dy = my - y

    distance = math.hypot(dx, dy)

    if distance == 0:
        return
    
    base_angle = math.atan2(dy, dx)
    
    for i in range(weapon["pellets"]):
        angle = base_angle + random.uniform(
            -weapon["spread"],
            weapon["spread"]
    )


    bullets.append({
        "x": float(x),
        "y": float(y),
        "vx": math.cos(angle) * weapon["speed"],
        "vy": math.sin(angle) * weapon["speed"],
        "damage": weapon["damage"],
        "radius": weapon["radius"],
        "colour": weapon["colour"]
        })
    
    last_shot = current_time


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

# Health and score
health = 100                          # Player starting health
max_health = 100                      # Maximum health
score = 0                             # Starting score
font = pygame.font.SysFont(None, 30)  # Font for text

# Invulnerability
last_hit = -1000                      # Last hit time
invulnerable_time = 1000              # 1 second

#3 enemies
enemies = []

for i in range(3):
    enemy_x = random.randint(20, WIDTH - 80)
    enemy_y = random.randint(20, HEIGHT - 80)

    enemies.append({
        "x": enemy_x,
        "y": enemy_y,
        "hp": 100,

    })
    
# NEW - Menu settings
game_state = "menu"

button = pygame.Rect(300, 300, 200, 60)
title_font = pygame.font.SysFont(None, 60)


# NEW - Reset game
def reset_game():
    global x, y, level, xp, xp_needed, enemies,bullets, last_shot
    global health, last_hit, score

    x = WIDTH // 2
    y = HEIGHT // 2

    level = 1
    xp = 0
    xp_needed = 100

    WEAPONS[selected_weapon]["damage"] = 25

    health = 100
    score = 0
    last_hit = -1000

    enemies = []
    bullets = []
    last_shot = 0

    for i in range(3):
        enemy_x = random.randint(20, WIDTH - 20)
        enemy_y = random.randint(20, HEIGHT - 20)

        # FIXED - Dictionary instead of list
        enemies.append({
            "x": enemy_x,
            "y": enemy_y,
            "hp": 100
        })


# Countdown
def countdown():
    for i in range(3, 0, -1):                         # Count 3, 2, 1
        screen.blit(background, (0, 0))               # Clear screen
        screen.blit(player, (x - radius, y - radius))  # Show player                           # Clear screen
         

        for enemy in enemies:                         # Show enemies
            pygame.draw.circle(screen, BLUE, (int(enemy["x"]), int(enemy["y"])), enemy_radius)

        text = font.render(str(i), True, BLUE)         # Countdown number
        screen.blit(text, (400, 300))                 # Show countdown
        pygame.display.flip()                         # Update screen
        pygame.time.wait(1000)                        # Wait 1 second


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

#Timer for when the last extra enemy spawned
last_enemy_spawn = 0



# Main game loop
while running:

    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:

                # Menu button clicks
                if game_state == "menu" or game_state == "game_over":
                    if button.collidepoint(event.pos):
                        reset_game()
                        countdown()
                        #Start the 5-seconds timer when a new game begins
                        last_enemy_spawn = pygame.time.get_ticks()

                        game_state = "playing"

                # Shooting
                elif game_state == "playing":
                    shoot_weapon(*event.pos)


 # NEW - Main menu
    if game_state == "menu":
        screen.blit(background, (0, 0))

        title = title_font.render("Smart Teams", True, (255, 255, 255))
        title_rect = title.get_rect(center=(WIDTH // 2, 200))
        screen.blit(title, title_rect)

        draw_button("PLAY GAME")

        # NEW - Game over menu
    elif game_state == "game_over":
        screen.blit(background, (0, 0))

        title = title_font.render("Smart Teams", True, (255, 255, 255))
        title_rect = title.get_rect(center=(WIDTH // 2, 200))
        screen.blit(title, title_rect)

        # FIXED - Inside game over section
        draw_button("PLAY AGAIN")

    
    elif game_state == "playing":

        # Add one enemy every 5 seconds while playing
        current_time = pygame.time.get_ticks()

        #spawn time decreases as score increases, but never goes below 500ms
        spawn_time = max(500, 5000 - int(score) * 100)

        if current_time - last_enemy_spawn >= spawn_time:
            enemy_x = random.randint(20, WIDTH - 20)
            enemy_y = random.randint(20, HEIGHT - 20)

            enemies.append({
                "x": enemy_x,
                "y": enemy_y,
                "hp": 100
            })

            last_enemy_spawn = current_time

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


   

        # Move bullets and check if they hit enemies
        for bullet in bullets[:]:

            bullet["x"] += bullet["vx"]
            bullet["y"] += bullet["vy"]

            # Remove bullets that leave the screen
            if (bullet["x"] < 0 or bullet["x"] > WIDTH or
                bullet["y"] < 0 or bullet["y"] > HEIGHT):
                bullets.remove(bullet)
                continue

            # Check if bullet hits an enemy
            for enemy in enemies[:]:
                dx = bullet["x"] - enemy["x"]
                dy = bullet["y"] - enemy["y"]

                distance = math.hypot(dx, dy)

                if distance < bullet["radius"] + enemy_radius:

                    # Damage enemy
                    enemy["hp"] -= bullet["damage"]

                    # Remove bullet
                    bullets.remove(bullet)

                    # Kill enemy when health reaches zero
                    if enemy["hp"] <= 0:
                        enemies.remove(enemy)

                    
                        # Give XP
                        xp += xp_per_kill

                        # Check for level up
                        if xp >= xp_needed:
                            xp -= xp_needed
                            level += 1
                            xp_needed += 50
                            #added damage to the selected weapon when leveling up
                            WEAPONS[selected_weapon]["damage"] += 25

                            print("LEVEL UP!", level)
                        
                    break

        # Draw the background
        screen.blit(background, (0, 0))

        current_time = pygame.time.get_ticks()  # Current time

        # Draw the circle
        if current_time - last_hit >= invulnerable_time:  # Normal player
            screen.blit(player, (x - radius, y - radius))  # Show player
        else:
            if (current_time // 100) % 2 == 0:  # Blink player
                screen.blit(player, (x - radius, y - radius))  # Show player


        # Draw bullets
        for bullet in bullets:
            pygame.draw.circle(
                screen,
                bullet["colour"],
                (int(bullet["x"]), int(bullet["y"])),
                bullet["radius"]
            )

        #Enemy moving and stuff
        for enemy in enemies:
            dx = x - enemy["x"]
            dy = y - enemy["y"]
            distance = math.sqrt(dx**2 + dy**2)

            if distance > 0:
                enemy["x"] += (dx / distance) * enemy_speed
                enemy["y"] += (dy / distance) * enemy_speed

            #enemy collision works? now works!
        for i in range(len(enemies)):
            for j in range(i + 1, len(enemies)):
                enemy1 = enemies[i]
                enemy2 = enemies[j]

                dx = enemy1["x"] - enemy2["x"]
                dy = enemy1["y"] - enemy2["y"]

                distance = math.sqrt(dx**2 + dy**2)

                min_distance = enemy_radius * 2

                if distance < min_distance:
                    if distance == 0:
                        dx = 1
                        dy = 0
                        distance = 1

                    overlap = min_distance - distance

                    enemy1["x"] += (dx / distance) * overlap / 2
                    enemy1["y"] += (dy / distance) * overlap / 2

                    enemy2["x"] -= (dx / distance) * overlap / 2
                    enemy2["y"] -= (dy / distance) * overlap / 2


        # Draw enemies and check if they touch the player
        for enemy in enemies:

            #circle for enimes
            pygame.draw.circle(
                screen,
                BLUE,
                (int(enemy["x"]), int(enemy["y"])),
                enemy_radius
            )

            # Calculate dis betwn enemy and playe
            dx = x - enemy["x"]
            dy = y - enemy["y"]
            distance = math.sqrt(dx**2 + dy**2)

        

            # attacking
            if distance < radius + enemy_radius:
                if current_time - last_hit >= invulnerable_time:  # Check invulnerability
                    health -= 10             # Lose 10 HP
                    last_hit = current_time  # Save hit time

                    if health <= 0:          # Check health
                        print("GAME OVER!")

                        # FIXED - Show game over menu
                        game_state = "game_over"
                        break

        # Scoreboard
        score += 1 / 60                   # Increase score every second
        score_text = font.render("Score: " + str(int(score)), True, (255, 255, 255))  # Score text
        screen.blit(score_text, (10, 10)) # Show score on screen

        # Health bar
        pygame.draw.rect(screen, RED, (10, 45, 200, 20))  # Red background
        pygame.draw.rect(screen, GREEN, (10, 45, 200 * max(0, health) / max_health, 20))  # Green health bar
        health_text = font.render("Health: " + str(max(0, health)), True, (255, 255, 255))  # Health text
        screen.blit(health_text, (220, 45))  # Show health on screen
        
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
