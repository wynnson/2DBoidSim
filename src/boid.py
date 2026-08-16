import math
import random

from dataclasses import dataclass, field
from src.config import *


@dataclass
class Boid:
    position: list[float]
    velocity: list[float]
    acceleration: list[float]
    color: tuple[int, int, int] = field(
        default_factory=lambda: (
            random.randint(0, 255),
            random.randint(0, 255),
            random.randint(0, 255)
        )
    )

    def clamp_speed(self) -> None:
        speed = math.sqrt(
            self.velocity[0] * self.velocity[0]
            + self.velocity[1] * self.velocity[1]
        )

        if speed > MAX_SPEED:
            scale = MAX_SPEED / speed
            self.velocity[0] *= scale
            self.velocity[1] *= scale

    def bounce_edges(self) -> None:
        self.position[0], self.velocity[0] = bounce_axis(
            self.position[0],
            self.velocity[0],
            SCREEN_WIDTH,
        )

        self.position[1], self.velocity[1] = bounce_axis(
            self.position[1],
            self.velocity[1],
            SCREEN_HEIGHT,
        )

    def update(self, dt) -> None:
        self.velocity[0] += self.acceleration[0] * dt
        self.velocity[1] += self.acceleration[1] * dt
        self.clamp_speed()

        self.position[0] += self.velocity[0] * dt
        self.position[1] += self.velocity[1] * dt
        self.bounce_edges()


def bounce_axis(position, velocity, max_value):
    if position < 0:
        return 0, -velocity

    if position > max_value:
        return max_value, -velocity

    return position, velocity


def get_dist(x1, x2, y1, y2) -> float:
    return math.sqrt((x1 - x2) * (x1 - x2) + (y1 - y2) * (y1 - y2))


def get_magnitude(a, b) -> float: 
    return math.sqrt((a * a) + (b * b))


def compute_avg(value: list, n: int) -> tuple[float, float]:
    return (value[0] / n, value[1] / n)


def steer_toward(
    direction: list[float],
    current_velocity: list[float],
    desired_speed: float,
) -> list[float]:
    magnitude = get_magnitude(direction[0], direction[1])

    if magnitude == 0:
        return [0.0, 0.0]

    desired_vx = direction[0] / magnitude * desired_speed
    desired_vy = direction[1] / magnitude * desired_speed

    return [
        desired_vx - current_velocity[0],
        desired_vy - current_velocity[1],
    ]


def get_neighbors(current_boid: Boid, boids: list[Boid]) -> list[Boid]:
    def is_valid(current_boid: Boid, comparison_boid: Boid) -> bool:
        if comparison_boid is current_boid:
            return False
        x1, y1 = current_boid.position
        x2, y2 = comparison_boid.position
        return get_dist(x1, x2, y1, y2) < MAX_DISTANCE

    neighbors = []
    for boid in boids:
        if not is_valid(current_boid, boid):
            continue
        neighbors.append(boid)

    return neighbors


def get_avg_forces(current_boid: Boid, neighbors: list[Boid]) -> tuple[list[float], list[float], list[float]]:
    alignment_force  = [0.0, 0.0]        # avg neighbor velocity
    cohesion_force   = [0.0, 0.0]        # avg neighbor position
    separation_force = [0.0, 0.0]        # avg weighted position

    x1, y1 = current_boid.position
    n = len(neighbors)

    if n == 0:
        return alignment_force, cohesion_force, separation_force

    for neighbor in neighbors:
        x2, y2 = neighbor.position
        vx2, vy2 = neighbor.velocity

        cohesion_force[0] += x2
        cohesion_force[1] += y2

        alignment_force[0] += vx2
        alignment_force[1] += vy2

        distance = get_dist(x1, x2, y1, y2)
        if distance == 0: continue
        separation_force[0] += (x1 - x2) / (distance * distance)
        separation_force[1] += (y1 - y2) / (distance * distance)

    avg_x, avg_y = compute_avg(cohesion_force, n)
    avg_vx, avg_vy = compute_avg(alignment_force, n)

    cohesion_direction = [avg_x - x1, avg_y - y1]       # need subtraction to get direction vec from positions
    alignment_direction = [avg_vx, avg_vy]

    cohesion_force = steer_toward(
        cohesion_direction,
        current_boid.velocity,
        DESIRED_SPEED
    )

    alignment_force = steer_toward(
        alignment_direction,
        current_boid.velocity,
        DESIRED_SPEED,
    )

    return alignment_force, cohesion_force, separation_force


def step(boids: list[Boid], dt) -> None:
    if len(boids) == 0:
        return

    for boid in boids:
        neighbors = get_neighbors(boid, boids)
        alignment_force, cohesion_force, separation_force = get_avg_forces(boid, neighbors)

        acceleration_x = (
            alignment_force[0]    * ALIGNMENT_WEIGHT
            + cohesion_force[0]   * COHESION_WEIGHT
            + separation_force[0] * SEPARATION_WEIGHT
        )

        acceleration_y = (
            alignment_force[1]    * ALIGNMENT_WEIGHT
            + cohesion_force[1]   * COHESION_WEIGHT
            + separation_force[1] * SEPARATION_WEIGHT
        )

        boid.acceleration = [acceleration_x, acceleration_y]

    for boid in boids:
        boid.update(dt)
