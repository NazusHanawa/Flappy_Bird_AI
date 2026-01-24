import pygame

class Bird:
    def __init__(self, x, y, width, height, color):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.color = color
        
        self.speed = 0
        self.flap_power = 400
        self.acceleration = 1200
        
    def update(self, dt, sky_y, ground_y, flap):
        if flap:
            self.flap()
        
        if self.y <= sky_y:
            self.speed = max(0, self.speed)
        elif self.y + self.height > ground_y >= ground_y:
            self.flap()

        self.y = min(self.y + self.speed * dt, ground_y)
        self.speed = self.speed + self.acceleration * dt
        
    def draw(self, screen):
        rect = pygame.Rect(self.x, self.y, self.width, self.height)
        pygame.draw.rect(screen, self.color, rect)
    
    def flap(self):
        self.speed = -self.flap_power