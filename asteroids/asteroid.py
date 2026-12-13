import pygame

from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event
import random


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += (self.velocity * dt)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        newang = random.uniform(20,50)
        asteroid1 = self.velocity.rotate(newang)
        asteroid2 = self.velocity.rotate(-newang)
        newsize = self.radius - ASTEROID_MIN_RADIUS
        nasteroid1 = Asteroid(self.position.x,self.position.y,newsize)
        nasteroid2 = Asteroid(self.position.x,self.position.y,newsize)
        nasteroid1.velocity = asteroid1*1.2
        nasteroid2.velocity = asteroid2*1.2
