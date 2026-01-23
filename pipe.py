import pygame
import random

class DoublePipe:
    def __init__(self, x, y, width, height, gap_size=0, gap_top=0):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        
        self.gap_size = gap_size
        self.gap_top = gap_top
        self.gap_bottom = gap_top + gap_size
        
        self.color = (100, 100, 100)
        self.x_speed = 200

    def update(self, dt):
        self.x -= self.x_speed * dt

    def draw(self, screen):
        top_rect = pygame.Rect(
            self.x, 
            self.y, 
            self.width, 
            self.gap_top
        )
        pygame.draw.rect(screen, self.color, top_rect)
        
        bottom_rect = pygame.Rect(
            self.x, 
            self.gap_bottom, 
            self.width, 
            abs(self.height - self.gap_bottom)
        )
        pygame.draw.rect(screen, self.color, bottom_rect)
        
    def randomize_gap_position(self):     
        self.gap_top = random.randint(0, self.height - self.gap_size)
        self.gap_bottom = self.gap_top + self.gap_size
        

        
    
    