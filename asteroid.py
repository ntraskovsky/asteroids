import pygame
import random

from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS, SPLIT_ASTEROID_SPEED
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")

        rand_angle = random.uniform(20, 51)
        new_roid_velocity_angle1 = self.velocity.rotate(rand_angle)
        new_roid_velocity_angle2 = self.velocity.rotate(-rand_angle)
        new_roid_radius = self.radius - ASTEROID_MIN_RADIUS
        new_roid_pos_x, new_roid_pos_y = self.position

        new_roid1, new_roid2 = (Asteroid(new_roid_pos_x, new_roid_pos_y, new_roid_radius),
                               Asteroid(new_roid_pos_x, new_roid_pos_y, new_roid_radius))
        new_roid1.velocity = new_roid_velocity_angle1 * SPLIT_ASTEROID_SPEED
        new_roid2.velocity = new_roid_velocity_angle2 * SPLIT_ASTEROID_SPEED


    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt