import random
from dataclasses import dataclass
from itertools import chain

from .agent import (
    Agent,
    AgentProps,
    create_agent,
    step_agent,
)
from .food import Food, FoodProps, create_food


@dataclass(frozen=True)
class World:
    foods: list[Food]
    agents: list[Agent]
    next_food_creation_turn: int


@dataclass
class WorldProps:
    agent_num: int
    food_num: int
    food_creation_turn: int


def random_coordinate(
    x_lim: tuple[float, float], y_lim: tuple[float, float], obj_size: float
) -> tuple[float, float]:
    return (
        random.uniform(x_lim[0], x_lim[1] - obj_size),
        random.uniform(y_lim[0], y_lim[1] - obj_size),
    )


def init_world(
    x_lim: tuple[float, float],
    y_lim: tuple[float, float],
    world_props: WorldProps,
    food_props: FoodProps,
    agent_props: AgentProps,
) -> World:
    foods = [
        create_food(
            random_coordinate(x_lim, y_lim, food_props.size),
            food_props.energy,
        )
        for _ in range(world_props.food_num)
    ]
    agents = [
        create_agent(random_coordinate(x_lim, y_lim, agent_props.size), agent_props.vel)
        for _ in range(world_props.agent_num)
    ]
    return World(foods, agents, world_props.food_creation_turn)


def step_world(
    world: World,
    x_lim: tuple[float, float],
    y_lim: tuple[float, float],
    world_props: WorldProps,
    food_props: FoodProps,
    agent_props: AgentProps,
) -> dict:
    vision_objects = (
        [
            ("x_lim", x_lim),
            ("y_lim", y_lim),
        ]
        + [("agent", agent.pos) for agent in world.agents]
        + [("food", food.pos) for food in world.foods]
    )

    agents, eaten_foods = (
        zip(*(step_agent(a, agent_props, vision_objects, world.foods) for a in world.agents))
        if world.agents
        else ([], [])
    )
    agents = list(filter(lambda a: a.energy > 0, agents))

    left_foods = list(filter(lambda f: f not in chain(*eaten_foods), world.foods))
    new_foods = (
        [
            create_food(random_coordinate(x_lim, y_lim, food_props.size), food_props.energy)
            for _ in range(world_props.food_num - len(left_foods))
        ]
        if world.next_food_creation_turn <= 0
        else []
    )
    foods = left_foods + new_foods

    next_food_creation_turn = (
        world_props.food_creation_turn
        if world.next_food_creation_turn <= 0
        else world.next_food_creation_turn - 1
    )

    return {
        "agents": agents,
        "foods": foods,
        "next_food_creation_turn": next_food_creation_turn,
    }
