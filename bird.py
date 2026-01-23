import pygame

class Bird:
    def __init__(self, x, y, width, height, color=(200, 200, 50)):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.color = color
        
        self.y_speed = 0
        self.y_acceleration = 1200
        
    def flap(self):
        self.y_speed = -400
        
    def update(self, dt):
        self.y += self.y_speed * dt
        self.y_speed = self.y_speed + self.y_acceleration * dt
        
    def draw(self, screen):
        rect = pygame.Rect(self.x, self.y, self.width, self.height)
        pygame.draw.rect(screen, self.color, rect)
    
    def in_sky(self):
        if self.y < 0:
            return True