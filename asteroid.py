from circleshape import CircleShape
import pygame
from logger import log_event
import random
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, surface):
        pygame.draw.circle(surface, "white", self.position , self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            angle = random.uniform(20, 50)
            angle1 = self.velocity.rotate(angle)
            angle2 = self.velocity.rotate(-angle)
            self.radius -= ASTEROID_MIN_RADIUS
            astroid_1 = Asteroid(self.position.x, self.position.y, self.radius)
            astroid_2 = Asteroid(self.position.x, self.position.y, self.radius)
            astroid_1.velocity = angle1 * 1.2
            astroid_2.velocity = angle2 * 1.2
            