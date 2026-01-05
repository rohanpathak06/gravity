import pygame

pygame.init()
screen = pygame.display.set_mode((400, 600))
clock = pygame.time.Clock()

y = 50
velocity = 0
g = 0.8
bounce = 0.7
radius = 20

running = True
while running:
    clock.tick(60)
    screen.fill((255, 255, 255))

    velocity += g
    y += velocity

    if y >= 600 - radius:
        y = 600 - radius
        velocity = -velocity * bounce
        if abs(velocity) < 0.5:
            velocity = 0

    pygame.draw.circle(screen, (0, 0, 255), (200, int(y)), radius)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    pygame.display.flip()

pygame.quit()
