import pygame
import random

from components.brain import Brain

class Bird:
    def __init__(self, x, y, width, height, color):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.color = color
        
        self.speed = 0
        self.flap_power = 300
        self.acceleration = 900
        self.brain = Brain(3)
        
    def update(self, dt, vision):
        flap = self.think(vision)
        if flap:
            self.flap()

        self.y = self.y + self.speed * dt
        self.speed = self.speed + self.acceleration * dt
        
    def draw(self, screen):
        rect = pygame.Rect(self.x, self.y, self.width, self.height)
        pygame.draw.rect(screen, self.color, rect)
    
    def flap(self):
        self.speed = -self.flap_power
        
    def think(self, vision_data):
        return self.brain.think(vision_data)