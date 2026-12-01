from dataclasses import dataclass


@dataclass(frozen=True)
class Food:
    pos: tuple[float, float]
    energy: int


@dataclass
class FoodProps:
    size: float
    energy: int


def create_food(pos: tuple[float, float], food_energy: int):
    return Food(pos, food_energy)
