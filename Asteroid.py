import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event
import random
# imports

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    
    def update(self, dt):
        self.position += self.velocity * dt
    def split(self):

        self.kill()

        if self.radius == ASTEROID_MIN_RADIUS:
            return

        log_event("asteroid_split")
        angle = random.uniform(20,50)
        first_astroid_vel = self.velocity.rotate(angle)
        secound_astroid_vel = self.velocity.rotate(angle*(-1))

        new_size = self.radius - ASTEROID_MIN_RADIUS

        secound_astroid = Asteroid(self.position.x, self.position.y, new_size)
        first_astroid = Asteroid(self.position.x, self.position.y, new_size)

        first_astroid.velocity = first_astroid_vel * 1.2
        secound_astroid.velocity = secound_astroid_vel * 1.2




