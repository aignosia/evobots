from collections.abc import Callable
from dataclasses import dataclass

import pygame

from agent import AGENT_COLOR, AGENT_SIZE, AGENT_TRACE_COLOR
from world import FOOD_SIZE, World, init_world, step_world

SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 800


def init_simulation():
    @dataclass
    class Simulation:
        world: World
        set_world: Callable | None
        draw_world: Callable | None

    simulation = Simulation(init_world(SCREEN_WIDTH, SCREEN_HEIGHT, 100, 10), None, None)

    def set_world(world_update: dict):
        simulation.world = World(**world_update)

    def draw_world(screen: pygame.Surface):
        screen.fill("#1a1a2e")
        for food in simulation.world.foods:
            pygame.draw.circle(screen, "#ffb300", food.pos, FOOD_SIZE)

        for agent in simulation.world.agents:
            pygame.draw.rect(
                screen,
                AGENT_TRACE_COLOR,
                (agent.prev_pos.x, agent.prev_pos.y, AGENT_SIZE, AGENT_SIZE),
            )
            pygame.draw.rect(
                screen, AGENT_COLOR, (agent.pos.x, agent.pos.y, AGENT_SIZE, AGENT_SIZE)
            )

    simulation.set_world = set_world
    simulation.draw_world = draw_world

    return simulation


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Evobot")
    clock = pygame.time.Clock()
    running = True

    simulation = init_simulation()

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        simulation.draw_world(screen)
        clock.tick(2)
        simulation.set_world(step_world(simulation.world))

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
