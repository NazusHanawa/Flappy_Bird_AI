import pygame
import random

from components.brain import Brain

class Bird:
    def __init__(self, x, y, width, height, color, sky, ground, vision):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.color = color
        self.sky = sky
        self.ground = ground
        self.vision = vision
        
        self.speed = 0
        self.flap_power = 300
        self.acceleration = 900
        self.brain = Brain(3)
        
    def update(self, dt):
        flap = self.think()
        if flap:
            self.flap()
        
        if self.y <= self.sky:
            self.speed = max(0, self.speed)
        elif self.y + self.height > self.ground >= self.ground:
            self.flap()

        self.y = min(self.y + self.speed * dt, self.ground)
        self.speed = self.speed + self.acceleration * dt
        
    def draw(self, screen):
        rect = pygame.Rect(self.x, self.y, self.width, self.height)
        pygame.draw.rect(screen, self.color, rect)
    
    def flap(self):
        self.speed = -self.flap_power
        
    def think(self):
        vision_data = self.vision.get_vision_data(self)
        return self.brain.think(vision_data)