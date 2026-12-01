from asyncio.log import logger
import random
import circleshape
import pygame # type: ignore
import constants
from logger import log_event

class Asteroid(circleshape.CircleShape):
    def __init__(
        self, x: float, y: float, radius: float, screen_width: int, screen_height: int
    ) -> None:
        super().__init__(x, y, radius)
        # Runtime bounds come from main; constants remain startup defaults.
        self.screen_width = screen_width
        self.screen_height = screen_height

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(
            screen,
            "white",
            self.position,
            self.radius,
            constants.LINE_WIDTH
        )

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt
        self.edge_wrap()

    def edge_wrap(self) -> None:
        if self.position.x < 0 - self.radius / 2:
            self.position.x = self.screen_width + self.radius
        elif self.position.x > self.screen_width + self.radius:
            self.position.x = 0 - self.radius
        if self.position.y < 0 - self.radius:
            self.position.y = self.screen_height + self.radius
        elif self.position.y > self.screen_height + self.radius:
            self.position.y = 0 - self.radius

    def resize(self, screen_width: int, screen_height: int) -> None:
        self.screen_width = screen_width
        self.screen_height = screen_height

    def split(self):
        self.kill()
        if self.radius <= constants.ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        new_random_angle = random.uniform(20, 50)
        pos_vector = self.velocity.rotate(new_random_angle)
        neg_vector = self.velocity.rotate(-new_random_angle)
        new_radius = self.radius - constants.ASTEROID_MIN_RADIUS
        new_asteroid1 = Asteroid(
            self.position.x, self.position.y, new_radius,
            self.screen_width, self.screen_height,
        )
        new_asteroid1.velocity = pos_vector * 1.2
        new_asteroid2 = Asteroid(
            self.position.x, self.position.y, new_radius,
            self.screen_width, self.screen_height,
        )
        new_asteroid2.velocity = neg_vector * 1.2
