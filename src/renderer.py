import math
import pygame

from src.boid import Boid
from src.config import BOID_SIZE


def draw_boid(screen, boid: Boid):
    x, y = boid.position
    vy = boid.velocity[1]
    vx = boid.velocity[0]

    angle = math.atan2(vy, vx)

    head   = (x + math.cos(angle) * BOID_SIZE, y + math.sin(angle) * BOID_SIZE)
    left   = (x + math.cos(angle + 2.5) * BOID_SIZE, y + math.sin(angle + 2.5) * BOID_SIZE)
    right  = (x + math.cos(angle - 2.5) * BOID_SIZE, y + math.sin(angle - 2.5) * BOID_SIZE)
    coords = [head, left, right]

    pygame.draw.polygon(screen, boid.color, coords)

# def draw_boid(screen, boid: Boid):
#     x, y = boid.position

#     pygame.draw.circle(
#         screen,
#         boid.color,
#         (int(x), int(y)),
#         BOID_SIZE,
#     )