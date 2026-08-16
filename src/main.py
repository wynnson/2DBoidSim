import pygame

from src.boid import step
from src.renderer import draw_boid
from src.spawner import spawn_boid_click, spawn_boid_start
from src.config import SCREEN_WIDTH, SCREEN_HEIGHT

pygame.init()
screen = pygame.display.set_mode(size=(SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Boids")

clock = pygame.time.Clock()
running = True
boids = spawn_boid_start()

try:
    while running:
        dt = clock.tick(60) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                boids.append(spawn_boid_click(event.pos))

        step(boids, dt)
        screen.fill((20, 20, 20))

        for boid in boids:
            draw_boid(screen, boid)

        pygame.display.flip()

except KeyboardInterrupt as e:
    print("Quitting")

finally:
    pygame.quit()