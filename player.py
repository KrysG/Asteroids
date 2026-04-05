import pygame
from circleshape import CircleShape
from constants import PLAYER_RADIUS, LINE_WIDTH, PLAYER_SHOOT_COOLDOWN_SECONDS, PLAYER_SHOOT_SPEED, PLAYER_TURN_SPEED, PLAYER_SPEED
from shot import Shot

class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.shoot_timer = 0
        

    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), width=LINE_WIDTH)

    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    def move(self, dt):
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector

    def shoot(self):
        if self.shoot_timer > 0:
            return  # still in cooldown, can't shoot

        self.shoot_timer = PLAYER_SHOOT_COOLDOWN_SECONDS  # reset cooldown timer        

        shot = Shot(self.position.x, self.position.y)
        direction = pygame.Vector2(0, 1).rotate(self.rotation)
        shot.velocity = direction * PLAYER_SHOOT_SPEED    

    def update(self, dt):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.rotate(-dt)      # Negative dt = rotate left (counter-clockwise)

        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.rotate(dt)                             # Positive dt = rotate right (clockwise)

        if keys[pygame.K_w] or keys[pygame.K_UP]:
            self.move(dt)                               # forward

        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            self.move(-dt)                              # backward

        if keys[pygame.K_SPACE]:
            self.shoot()                                # shoot a bullet

        if self.shoot_timer > 0:
            self.shoot_timer -= dt                      # update the shoot timer