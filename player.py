from circleshape import *
from constants import *
from shot import *

class Player(CircleShape):
    def __init__(self,x,y):
        super().__init__(x,y,PLAYER_RADIUS)
        self.rotation = 0
        self.cool_down = 0
     # in the Player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def draw(self,screen):
        pygame.draw.polygon(screen,"white", self.triangle(), LINE_WIDTH)
    
    def rotate(self,delta_time):
        self.rotation += PLAYER_TURN_SPEED * delta_time
    
    def update(self, dt):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_SPACE]:
            self.shoot()
        
        
        self.cool_down -= dt
    
    def move(self,dt):
        new_pos = pygame.Vector2(0,1).rotate(self.rotation)
        new_pos *= (PLAYER_SPEED * dt)
        self.position += new_pos
    
    def shoot(self):
        if self.cool_down > 0:
            pass
        else:
            shot = Shot(self.position.x, self.position.y, SHOT_RADIUS)
            unit_vector = pygame.Vector2(0, 1).rotate(self.rotation)
            unit_vector *= PLAYER_SHOOT_SPEED
            shot.velocity = unit_vector
            self.cool_down = PLAYER_SHOOT_COOLDOWN_SECONDS