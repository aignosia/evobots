import math
import random
from dataclasses import dataclass
from functools import reduce

from .food import Food


@dataclass(frozen=True)
class Agent:
    pos: tuple[float, float]
    direction: tuple[float, float]
    vision: list[tuple[str, tuple[float, float]]]
    prev_pos: tuple[float, float]
    energy: int


@dataclass
class AgentProps:
    size: float
    color: str
    trace_color: str
    vel: float
    vision_dist: float
    move_energy: int


def agent_next_direction(velocity: float) -> tuple[float, float]:
    x_vel = random.choice([-velocity, 0, velocity])
    y_vel = random.choice([-velocity, 0, velocity]) if x_vel == 0 else 0
    return x_vel, y_vel


def update_agent_vision(
    agent: Agent, vision_dist: float, vision_objects: list[tuple[str, tuple[float, float]]]
) -> list[tuple[str, tuple[float, float]]]:
    visible_objects = list(
        filter(lambda o: math.dist(agent.pos, o[1]) <= vision_dist, vision_objects)
    )
    return visible_objects


def eat_foods(agent_pos: tuple[float, float], agent_props: AgentProps, foods: list[Food]):
    agent_eaten_foods = list(
        filter(
            lambda f: (
                agent_pos[0] <= f.pos[0] <= agent_pos[0] + agent_props.size
                and agent_pos[1] <= f.pos[1] <= agent_pos[1] + agent_props.size
            ),
            foods,
        )
    )
    return agent_eaten_foods


def create_agent(pos: tuple[float, float], vel: float) -> Agent:
    return Agent(pos, agent_next_direction(vel), [], pos, 100)


def step_spatial_state(
    agent: Agent,
    agent_size: float,
    vel: float,
    objects: list[tuple[str, tuple[float, float]]],
) -> dict:
    x_lim = next(filter(lambda o: o[0] == "x_lim", objects))[1]
    y_lim = next(filter(lambda o: o[0] == "y_lim", objects))[1]
    direction = agent_next_direction(vel)
    obstacles = filter(
        lambda o: o[0] == "agent" and math.dist(agent.pos, o[1]) < agent_size and o[1] != agent.pos,
        objects,
    )
    for obstacle in obstacles:
        if agent.pos[0] - obstacle[1][0] < agent_size * 1.5:
            direction = (0, direction[1] if direction[1] != 0 else vel)
        if agent.pos[1] - obstacle[1][1] < agent_size * 1.5:
            direction = (direction[0] if direction[0] != 0 else vel, 0)
    prev_pos = agent.pos
    pos = (agent.pos[0] + agent.direction[0], agent.pos[1] + agent.direction[1])
    if pos[0] < x_lim[0]:
        pos = (x_lim[0], pos[1])
        direction = (0, direction[1])
    if pos[0] + agent_size > x_lim[1]:
        pos = (x_lim[1] - agent_size, pos[1])
        direction = (0, direction[1])
    if pos[1] < y_lim[0]:
        pos = (pos[0], y_lim[0])
        direction = (direction[0], 0)
    if pos[1] + agent_size > y_lim[1]:
        pos = (pos[0], y_lim[1] - agent_size)
        direction = (direction[0], 0)

    return {"pos": pos, "direction": direction, "prev_pos": prev_pos}


def step_agent(
    agent: Agent,
    agent_props: AgentProps,
    vision_objects: list[tuple[str, tuple[float, float]]],
    foods: list[Food],
):
    spatial_state = step_spatial_state(agent, agent_props.size, agent_props.vel, vision_objects)
    left_energy = (
        agent.energy - agent_props.move_energy
        if spatial_state["pos"] != spatial_state["prev_pos"]
        else agent.energy
    )
    vision = update_agent_vision(agent, agent_props.vision_dist, vision_objects)
    agent_eaten_foods = eat_foods(spatial_state["pos"], agent_props, foods)
    delta_energy = (
        reduce(lambda x, y: x + y, (f.energy for f in agent_eaten_foods))
        if agent_eaten_foods
        else 0
    )
    energy = left_energy + delta_energy
    return Agent(
        spatial_state["pos"], spatial_state["direction"], vision, spatial_state["prev_pos"], energy
    ), agent_eaten_foods
