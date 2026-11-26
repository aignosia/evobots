import random
from copy import deepcopy
from dataclasses import dataclass

import pygame

from agent import AGENT_SIZE, Agent, create_agent, draw_agent, move_agent
from food import FOOD_SIZE, Food, create_food, draw_food


@dataclass
class World:
    width: float
    height: float
    foods: list[Food]
    agents: list[Agent]


def init_world(screen: pygame.Surface, width: float, height: float, food_num: int, agent_num: int):
    foods = [
        create_food(
            (
                random.uniform(FOOD_SIZE, width - FOOD_SIZE),
                random.uniform(FOOD_SIZE, height - FOOD_SIZE),
            ),
            random.randint(0, 100),
        )
        for _ in range(food_num)
    ]
    agents = [
        create_agent(
            "teal",
            (
                random.uniform(AGENT_SIZE, width - AGENT_SIZE),
                random.uniform(AGENT_SIZE, height - AGENT_SIZE),
            ),
            screen,
        )
        for _ in range(agent_num)
    ]

    return World(width, height, foods, agents)


def animate_agent(screen: pygame.Surface, agent: Agent, world: World, dt: float):
    new_agent = deepcopy(agent)
    draw_agent(new_agent, screen)
    new_agent = move_agent(new_agent, dt, (0, world.width), (0, world.height))
    return new_agent


def step_world(screen: pygame.Surface, world: World, dt: float):
    new_world = deepcopy(world)

    [draw_food(screen, f) for f in new_world.foods]
    new_world.agents = [animate_agent(screen, a, world, dt) for a in new_world.agents]

    return new_world
