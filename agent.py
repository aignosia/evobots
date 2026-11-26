import random
from collections.abc import Sequence
from copy import deepcopy
from dataclasses import dataclass

import pygame

AGENT_SIZE: float = 20
AGENT_VELOCITY: int = 10


@dataclass
class Agent:
    color: pygame.Color | int | str | Sequence[int]
    pos: pygame.Vector2
    vel: pygame.Vector2


def agent_velocity():
    x_vel = random.choice([-AGENT_VELOCITY, 0, AGENT_VELOCITY])
    y_vel = random.choice([-AGENT_VELOCITY, AGENT_VELOCITY]) if x_vel == 0 else 0
    return pygame.Vector2(x_vel, y_vel)


def create_agent(
    color: pygame.Color | int | str | Sequence[int],
    pos: tuple[float, float],
    screen: pygame.Surface,
):
    if (
        pos[0] < 0 + AGENT_SIZE / 2
        or pos[0] > screen.get_width() - AGENT_SIZE / 2
        or pos[1] < 0 + AGENT_SIZE / 2
        or pos[1] > screen.get_height() - AGENT_SIZE / 2
    ):
        raise Exception("Agent position is beyond screen limit.")
    return Agent(
        color,
        pygame.Vector2(pos),
        pygame.Vector2(agent_velocity()),
    )


def draw_agent(agent: Agent, screen: pygame.Surface):
    pygame.draw.rect(screen, agent.color, (agent.pos.x, agent.pos.y, AGENT_SIZE, AGENT_SIZE))


def move_agent(agent: Agent, x_limits: tuple[float, float], y_limits: tuple[float, float]):
    new_agent = deepcopy(agent)
    new_agent.vel = pygame.Vector2(agent_velocity())
    new_agent.pos += new_agent.vel
    if new_agent.pos.x < x_limits[0]:
        new_agent.pos.x = x_limits[0]
        new_agent.vel.x = 0
    if new_agent.pos.x + AGENT_SIZE > x_limits[1]:
        new_agent.pos.x = x_limits[1] - AGENT_SIZE
        new_agent.vel.x = 0
    if new_agent.pos.y < y_limits[0]:
        new_agent.pos.y = y_limits[0]
        new_agent.vel.y = 0
    if new_agent.pos.y + AGENT_SIZE > y_limits[1]:
        new_agent.pos.y = y_limits[1] - AGENT_SIZE
        new_agent.vel.y = 0
    return new_agent
