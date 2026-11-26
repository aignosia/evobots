from dataclasses import dataclass

import pygame

FOOD_SIZE = 5


@dataclass
class Food:
    pos: tuple[float, float]
    energy: int


def create_food(pos: tuple[float, float], energy: int):
    return Food(pos, energy)


def draw_food(screen: pygame.Surface, food: Food):
    pygame.draw.circle(screen, "#ffb300", food.pos, FOOD_SIZE)
