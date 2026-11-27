import random
from dataclasses import dataclass

import pygame

AGENT_SIZE: float = 20
AGENT_VELOCITY: float = 20
AGENT_VISION_DIST: float = 50
AGENT_COLOR: str = "teal"
AGENT_TRACE_COLOR: str = "#0d3d3d"
AGENT_MOVE_ENERGY: int = 2


@dataclass(frozen=True)
class Agent:
    pos: pygame.Vector2
    vel: pygame.Vector2
    vision: list[tuple[str, pygame.Vector2]]
    prev_pos: pygame.Vector2
    energy: int


def agent_velocity() -> pygame.Vector2:
    x_vel = random.choice([-AGENT_VELOCITY, 0, AGENT_VELOCITY])
    y_vel = random.choice([-AGENT_VELOCITY, 0, AGENT_VELOCITY]) if x_vel == 0 else 0
    return pygame.Vector2(x_vel, y_vel)


def agent_vision(
    agent: Agent, objects: list[tuple[str, pygame.Vector2]]
) -> list[tuple[str, pygame.Vector2]]:
    visible_objects = list(
        filter(lambda o: agent.pos.distance_to(o[1]) <= AGENT_VISION_DIST, objects)
    )
    return visible_objects


def create_agent(
    pos: tuple[float, float],
) -> Agent:
    return Agent(pygame.Vector2(pos), agent_velocity(), [], pygame.Vector2(pos), 100)


def next_agent_spatial_state(
    agent: Agent,
    objects: list[tuple[str, pygame.Vector2]],
) -> dict:
    x_lim = next(filter(lambda o: o[0] == "x_lim", objects))[1]
    y_lim = next(filter(lambda o: o[0] == "y_lim", objects))[1]
    obstacles = filter(
        lambda o: (
            o[0] == "agent" and agent.pos.distance_to(o[1]) < AGENT_SIZE and o[1] is not agent.pos
        ),
        objects,
    )
    for obstacle in obstacles:
        if agent.pos.x - obstacle[1].x < AGENT_SIZE:
            agent.vel.x *= -1
        if agent.pos.y - obstacle[1].y < AGENT_SIZE:
            agent.vel.y *= -1
    prev_pos = agent.pos
    pos = agent.pos + agent.vel
    if pos.x < x_lim[0]:
        pos.x = x_lim[0]
        agent.vel.x = 0
    if pos.x + AGENT_SIZE > x_lim[1]:
        pos.x = x_lim[1] - AGENT_SIZE
        agent.vel.x = 0
    if pos.y < y_lim[0]:
        pos.y = y_lim[0]
        agent.vel.y = 0
    if pos.y + AGENT_SIZE > y_lim[1]:
        pos.y = y_lim[1] - AGENT_SIZE
        agent.vel.y = 0

    return {"pos": pos, "vel": agent_velocity(), "prev_pos": prev_pos}


def next_agent_state(
    agent: Agent,
    objects: list[tuple[str, pygame.Vector2]],
) -> dict:
    next_state = next_agent_spatial_state(agent, objects)
    next_state["energy"] = (
        agent.energy - AGENT_MOVE_ENERGY
        if next_state["pos"] != next_state["prev_pos"]
        else agent.energy
    )
    next_state["vision"] = agent_vision(agent, objects)
    return next_state
