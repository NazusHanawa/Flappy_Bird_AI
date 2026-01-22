import pygame

class Background:
    def __init__(self, x, y, width, height, image_path, animation_speed):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.animation_speed = animation_speed
        self.animation_value = 0
        
        image = pygame.image.load(image_path).convert()
        image = pygame.transform.scale(image, (width, height))
        self.image = image
        
        self.surface = pygame.surface.Surface((width, height))
        
    def update(self, dt):
        self.animation_value += self.animation_speed * dt
        if self.animation_value >= 1:
            self.animation_value = 0
        
    def render(self):
        self.surface.fill((0, 0, 0, 0))
        
        animation_x = -self.width * self.animation_value
        self.surface.blit(self.image, (animation_x, 0))
        self.surface.blit(self.image, (animation_x + self.width, 0))
        
        return self.surface