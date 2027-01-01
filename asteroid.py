from circleshape import CircleShape
import pygame
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event
import random


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float):
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface, color: str = "white"):
        pygame.draw.circle(screen, color, self.position,
                           self.radius, LINE_WIDTH)

    def update(self, dt: float):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius < ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle = random.uniform(20, 50)
        rotation1 = self.velocity.rotate(angle)
        rotation2 = self.velocity.rotate(-angle)
        newRadius = self.radius - ASTEROID_MIN_RADIUS
        asteroid1 = Asteroid(self.position.x, self.position.y, newRadius)
        asteroid2 = Asteroid(self.position.x, self.position.y, newRadius)
        asteroid1.velocity = rotation1 * 1.2
        asteroid2.velocity = rotation2 * 1.2
