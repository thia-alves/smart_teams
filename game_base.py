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

#3 enemies
enemies = []

for i in range(3):
    enemy_x = random.randint(20, WIDTH - 80)
    enemy_y = random.randint(20, HEIGHT - 80)

    enemies.append({
        "x": enemy_x,
        "y": enemy_y,
        "hp": 100,

    }
        )


# Game clock
clock = pygame.time.Clock()
running = True

# Main game loop
while running:
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if event.type == pygame.MOUSEBUTTONDOWN:
        if event.button == 1:
            shoot_weapon(*event.pos)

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

                break

   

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

        

        #attacking
        if distance < radius + enemy_radius:
            print("GAME OVER!")
            running = False

    # Update the display
    pygame.display.flip()

    # Limit the game to 60 FPS
    clock.tick(60)

# Quit Pygame
pygame.quit()
