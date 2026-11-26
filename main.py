import pygame

from world import init_world, step_world

WIDTH = 1000
HEIGHT = 800

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Evobot")
clock = pygame.time.Clock()
running = True
dt = 0


world = init_world(screen, WIDTH, HEIGHT, 200, 10)

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill("#1a1a2e")
    world = step_world(screen, world, dt)

    pygame.display.flip()
    dt = clock.tick(60) / 1000

pygame.quit()
