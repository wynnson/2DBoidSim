import math
import random

from src.boid import Boid
from src.config import SCREEN_WIDTH, SCREEN_HEIGHT, INIT_SPEED


def spawn_boid_click(position: tuple[int, int]) -> Boid:
    angle = random.uniform(0, 2 * math.pi)
    velocity = [
        math.cos(angle) * INIT_SPEED,
        math.sin(angle) * INIT_SPEED
    ]

    return Boid(
        position=[float(position[0]), float(position[1])],
        velocity=velocity,
        acceleration=[0.0, 0.0]
    )


def spawn_boid_start(num: int = 500) -> list[Boid]:
    boids = []
    for _ in range(num):
        angle = random.uniform(0, 2 * math.pi)
        position = [random.randint(0, SCREEN_WIDTH), random.randint(0, SCREEN_HEIGHT)]
        velocity = [math.cos(angle) * INIT_SPEED, math.sin(angle) * INIT_SPEED]

        boid = Boid(
            position=position,
            velocity=velocity,
            acceleration=[0.0, 0.0]
        )

        boids.append(boid)

    return boids