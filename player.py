import pygame # type: ignore
import constants
import circleshape
from shot import Shot

class Player(circleshape.CircleShape):
    def __init__(self, x, y, screen_width: int, screen_height: int):
        super().__init__(x, y, constants.PLAYER_RADIUS)
        # Runtime bounds come from main; constants remain startup defaults.
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.rotation = 0
        self.shoot_timer = 0.0
        self.thrust = 0.0

    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.polygon(
            screen, 
            "white", 
            self.triangle(), 
            constants.LINE_WIDTH
        )

    def rotate(self, dt: float) -> None:
        self.rotation += constants.PLAYER_TURN_SPEED * dt

    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()
        self.shoot_timer -= dt

        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_SPACE]:
            self.shoot() 
        if keys[pygame.K_ESCAPE]:
            pygame.quit()
            exit()

        self.edge_wrap()
        self.apply_thrust(dt)
        self.move(dt)

    def edge_wrap(self) -> None:
        if self.position.x < 0 - self.radius / 2:
            self.position.x = self.screen_width + self.radius / 2
        elif self.position.x > self.screen_width + self.radius / 2:
            self.position.x = 0 - self.radius / 2
        if self.position.y < 0 - self.radius / 2:
            self.position.y = self.screen_height + self.radius / 2
        elif self.position.y > self.screen_height + self.radius / 2:
            self.position.y = 0 - self.radius / 2

    def resize(self, screen_width: int, screen_height: int) -> None:
        self.screen_width = screen_width
        self.screen_height = screen_height

    def apply_thrust(self, dt: float) -> None:
        keys = pygame.key.get_pressed()

        if keys[pygame.K_w] and self.thrust < constants.PLAYER_MAX_THRUST:
            self.thrust += constants.PLAYER_THRUST_FACTOR * dt
            return
        if keys[pygame.K_s] and self.thrust > -constants.PLAYER_MAX_THRUST:
            self.thrust -= constants.PLAYER_THRUST_FACTOR * dt
            return
        if self.thrust > 0:
            self.thrust -= constants.PLAYER_THRUST_FACTOR * dt
            return
        if self.thrust < 0:
            self.thrust += constants.PLAYER_THRUST_FACTOR / constants.PLAYER_INERTIA_FACTOR * dt
            return

    def move(self, dt: float) -> None:
        unit_vector = pygame.Vector2(0, 1) 
        rotated_vector = unit_vector.rotate(self.rotation) * self.thrust
        rotated_with_speed_vector = rotated_vector * constants.PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector

    def shoot(self):
        if self.shoot_timer > 0:
            return
        self.shoot_timer = constants.PLAYER_SHOOT_COOLDOWN_SECONDS
        new_shot = Shot(self.position.x, self.position.y)
        new_shot.velocity = pygame.Vector2(0, 1).rotate(self.rotation) * constants.PLAYER_SHOOT_SPEED
        



        