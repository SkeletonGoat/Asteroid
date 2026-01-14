import circleshape
import pygame
import random
from logger import log_state, log_event
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS

class Asteroid(circleshape.CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()

        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        
        log_event("asteroid_split")

        angle = random.uniform(20, 50)

        new_vector = self.velocity.rotate(angle)
        second_new_vector = self.velocity.rotate(-angle)
        
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        new_asteroid1 = Asteroid(self.position.x, self.position.x, new_radius)
        new_asteroid2 = Asteroid(self.position.x, self.position.x, new_radius)
        new_asteroid1.velocity = new_vector * 1.2
        new_asteroid2.velocity = second_new_vector * 1.2



