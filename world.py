import random
from copy import deepcopy
from dataclasses import dataclass
from functools import reduce

import pygame

from agent import AGENT_SIZE, Agent, create_agent, next_agent_state

FOOD_SIZE = 5
FOOD_ENERGY = 10
FOOD_CREATION_TURN = 10


@dataclass(frozen=True)
class World:
    width: float
    height: float
    foods: list[Food]
    agents: list[Agent]
    food_num: int
    next_food_creation_turn: int


@dataclass(frozen=True)
class Food:
    pos: pygame.Vector2
    energy: int


def create_food(pos: tuple[float, float]):
    return Food(pygame.Vector2(pos), FOOD_ENERGY)


def random_coordinate(
    x_lim: tuple[float, float], y_lim: tuple[float, float], obj_size: float
) -> tuple[float, float]:
    return (
        random.uniform(x_lim[0], x_lim[1] - obj_size),
        random.uniform(y_lim[0], y_lim[1] - obj_size),
    )


def init_world(width: float, height: float, food_num: int, agent_num: int) -> World:
    foods = [
        create_food(random_coordinate((0, width), (0, height), FOOD_SIZE)) for _ in range(food_num)
    ]
    agents = [
        create_agent(random_coordinate((0, width), (0, height), AGENT_SIZE))
        for _ in range(agent_num)
    ]
    return World(width, height, foods, agents, food_num, FOOD_CREATION_TURN)


def step_world(world: World) -> dict:
    objects = (
        [
            ("x_lim", pygame.Vector2((0, world.width))),
            ("y_lim", pygame.Vector2((0, world.height))),
        ]
        + [("agent", agent.pos) for agent in world.agents]
        + [("food", food.pos) for food in world.foods]
    )

    next_agent_states = (next_agent_state(a, objects) for a in world.agents)

    new_foods = deepcopy(world.foods)

    new_agents = []
    for agent_state in next_agent_states:
        eaten_foods = list(
            filter(
                lambda f: (
                    agent_state["pos"].x <= f.pos.x <= agent_state["pos"].x + AGENT_SIZE
                    and agent_state["pos"].y <= f.pos.y <= agent_state["pos"].y + AGENT_SIZE
                ),
                world.foods,
            )
        )

        if eaten_foods:
            agent_state["energy"] += reduce(lambda x, y: x + y, (f.energy for f in eaten_foods))
            for food in eaten_foods:
                new_foods.remove(food)

        if agent_state["energy"] > 0:
            new_agents.append(Agent(**agent_state))

    next_food_creation_turn = world.next_food_creation_turn - 1
    if world.next_food_creation_turn <= 0:
        new_foods += [
            create_food(random_coordinate((0, world.width), (0, world.height), FOOD_SIZE))
            for _ in range(world.food_num - len(new_foods))
        ]
        next_food_creation_turn = FOOD_CREATION_TURN

    return {
        "width": world.width,
        "height": world.height,
        "agents": new_agents,
        "foods": new_foods,
        "food_num": world.food_num,
        "next_food_creation_turn": next_food_creation_turn,
    }
