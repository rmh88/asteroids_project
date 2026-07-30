from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
import pygame
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        # must override
        pygame.draw.circle(screen, color ='white', center = (self.position), radius = self.radius, width = LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        first_asteroid_angle = random.uniform(20, 50)
        second_asteroid_angle = random.uniform(-20, -50)
        asteroid_1_vector = self.velocity.rotate(first_asteroid_angle)
        asteroid_2_vector = self.velocity.rotate(second_asteroid_angle)
        asteroid_radius = self.radius - ASTEROID_MIN_RADIUS
        new_asteroid_1 = Asteroid(self.position.x, self.position.y, asteroid_radius)
        new_asteroid_1.velocity = asteroid_1_vector * 1.2
        new_asteroid_2 = Asteroid(self.position.x, self.position.y, asteroid_radius)
        new_asteroid_2.velocity = asteroid_2_vector * 1.2
