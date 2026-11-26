import pygame

from world import init_world, step_world

WIDTH = 1000
HEIGHT = 800

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Evobot")
clock = pygame.time.Clock()
running = True

world = init_world(screen, WIDTH, HEIGHT, 200, 10)

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill("#1a1a2e")

    dt = clock.tick(2)
    world = step_world(screen, world)

    pygame.display.flip()

pygame.quit()
