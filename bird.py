import pygame

class Bird:
    def __init__(self, x, y, width, height, image_path):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        
        self.y_speed = 0
        self.y_acceleration = 1200
        
        image = pygame.image.load(image_path).convert()
        image = pygame.transform.scale(image, (width, height))
        self.image = image
        
    def jump(self):
        self.y_speed = -400
        
    def update(self, dt):
        self.y += self.y_speed * dt
        self.y_speed = self.y_speed + self.y_acceleration * dt
        
    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))