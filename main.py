from collections.abc import Callable
from dataclasses import dataclass

import pygame

from agent import AgentProps
from world import FoodProps, World, WorldProps, init_world, step_world


@dataclass
class ScreenProps:
    width: float
    height: float


def init_simulation(
    screen_props: ScreenProps,
    world_props: WorldProps,
    agent_props: AgentProps,
    food_props: FoodProps,
):
    @dataclass
    class Simulation:
        world: World
        set_world: Callable | None
        draw_world: Callable | None

    simulation = Simulation(
        init_world(
            (0, screen_props.width), (0, screen_props.height), world_props, food_props, agent_props
        ),
        None,
        None,
    )

    def set_world(world_update: dict):
        simulation.world = World(**world_update)

    def draw_world(screen: pygame.Surface):
        screen.fill("#1a1a2e")
        for food in simulation.world.foods:
            pygame.draw.circle(screen, "#ffb300", food.pos, food_props.size)

        for agent in simulation.world.agents:
            pygame.draw.rect(
                screen,
                agent_props.trace_color,
                (agent.prev_pos[0], agent.prev_pos[1], agent_props.size, agent_props.size),
            )
            pygame.draw.rect(
                screen,
                agent_props.color,
                (agent.pos[0], agent.pos[1], agent_props.size, agent_props.size),
            )

    simulation.set_world = set_world
    simulation.draw_world = draw_world

    return simulation


def main():
    pygame.init()
    screen_props = ScreenProps(width=1000, height=800)
    screen = pygame.display.set_mode((screen_props.width, screen_props.height))
    pygame.display.set_caption("Evobot")
    clock = pygame.time.Clock()
    running = True

    world_props = WorldProps(agent_num=10, food_num=100, food_creation_turn=10)
    agent_props = AgentProps(
        size=20, color="teal", trace_color="#0d3d3d", vel=20, vision_dist=50, move_energy=2
    )
    food_props = FoodProps(size=5, energy=10)
    simulation = init_simulation(screen_props, world_props, agent_props, food_props)

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        simulation.draw_world(screen)
        clock.tick(2)
        simulation.set_world(
            step_world(
                simulation.world,
                (0, screen_props.width),
                (0, screen_props.height),
                world_props,
                food_props,
                agent_props,
            )
        )

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
