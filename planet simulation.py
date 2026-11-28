import pygame

pygame.init()

win_width, win_height = 1280, 720

pygame.display.set_caption("planet simulation")
screen = pygame.display.set_mode((win_width, win_height))
clock = pygame.time.Clock()

running = True

# Positions
sun_pos = pygame.Vector2(win_width / 2, win_height / 2)
planet_pos = pygame.Vector2(850, 350)

# Physics
mu = 7000000

# Initial velocity
direction = planet_pos - sun_pos
r = direction.length()

tangent = pygame.Vector2(-direction.y, direction.x).normalize()

orbital_speed = (mu / r) ** 0.5
velocity = tangent * orbital_speed

# Trail
trail = []

while running:

    dt = clock.tick(60) / 1000

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill("black")

    # Direction towards Sun
    direction = sun_pos - planet_pos
    distance = direction.length()

    if distance > 0:

        direction_n = direction.normalize()

        # Gravitational acceleration
        acceleration_magnitude = mu / distance**2
        acceleration = direction_n * acceleration_magnitude

        # Update velocity
        velocity += acceleration * dt

        # Update position
        planet_pos += velocity * dt

    # Store trail
    trail.append((int(planet_pos.x), int(planet_pos.y)))

    if len(trail) > 500:
        trail.pop(0)

    if len(trail) > 1:
        pygame.draw.lines(screen, "white", False, trail, 1)

    # Sun
    pygame.draw.circle(screen, "yellow",(int(sun_pos.x), int(sun_pos.y)), 35)

    # Planet
    pygame.draw.circle(screen, "#28AECF",(int(planet_pos.x), int(planet_pos.y)), 12)

    pygame.display.flip()

pygame.quit()