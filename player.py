import pygame

from circleshape import CircleShape
from constants import (PLAYER_RADIUS, PLAYER_TURN_SPEED, 
                       PLAYER_SPEED, PLAYER_SHOOT_SPEED, 
                       PLAYER_SHOOT_COOLDOWN_SECONDS, LINE_WIDTH)
from shot import Shot


class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.cooldown = 0

    # in the Player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def shoot(self):
        if self.cooldown > 0:
            return
        shot = Shot(self.position.x, self.position.y)
        shot_vector = pygame.Vector2(0, 1)
        shot_vector_direction = shot_vector.rotate(self.rotation)
        shot.velocity = shot_vector_direction * PLAYER_SHOOT_SPEED
        self.cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS

    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)

    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    def move(self, dt):
        unit_vector = pygame.Vector2(0, 1)
        rotate_vector = unit_vector.rotate(self.rotation)
        rotate_vector_with_speed = rotate_vector * PLAYER_SPEED * dt
        self.position += rotate_vector_with_speed

    def update(self, dt):
        keys = pygame.key.get_pressed()

        if self.cooldown > 0:
            self.cooldown -= dt

        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_SPACE]:
            self.shoot()