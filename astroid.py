from circleshape import *
from constants import *
import random

class Astroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    def draw(self,screen):
        pygame.draw.circle(screen,"white",self.position,self.radius,2)
    def update(self,dt):
        self.position += self.velocity * dt 
    def split(self):
        if(self.radius <= ASTEROID_MIN_RADIUS):
            self.kill()
            return
        random_angle = random.uniform(20,50)
        new_v_vector1 = self.velocity.rotate(random_angle)
        new_v_vector2 = self.velocity.rotate(-random_angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        newAstroid1 = Astroid(self.position[0],self.position[1],new_radius)
        newAstroid2 = Astroid(self.position[0],self.position[1],new_radius)
        newAstroid1.velocity = new_v_vector1 * 1.2
        newAstroid2.velocity = new_v_vector2 * 1.2
        self.kill()

