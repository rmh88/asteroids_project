import pygame

from constants import LINE_WIDTH


# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    containers: tuple[pygame.sprite.Group, ...]

    def __init__(self, x: float, y: float, radius: float) -> None:
        # we will be using this later
        if hasattr(self, "containers"):
            super().__init__(*self.containers)
        else:
            super().__init__()

        self.position: pygame.Vector2 = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen: pygame.Surface) -> None:
        # must override
        pygame.draw.polygon(screen, color ='white', points = self.triangle(), width = LINE_WIDTH)

    def update(self, dt: float) -> None:
        # must override
        pass

    def collides_with(self, other):
        distance_between = self.position.distance_to(other.position)
        radius_dist = self.radius + other.radius
        if distance_between > radius_dist:
            return False
        else:
            return True
