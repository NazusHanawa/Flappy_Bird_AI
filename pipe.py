import pygame
    
class DoublePipe:
    def __init__(self, x, y, width, height, gap_top, gap_bottom, image_path):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.gap_top = gap_top
        self.gap_bottom = gap_bottom
        
        base_image = pygame.image.load(image_path).convert()
        image_top = pygame.transform.scale(base_image, (width, gap_top))
        self.image_top = pygame.transform.flip(image_top, False, True)
        self.image_bottom = pygame.transform.scale(base_image, (width, height - gap_bottom))
        
        self.x_speed = 200
        
    def update(self, dt):
        self.x -= self.x_speed * dt
        
    def draw(self, screen):
        screen.blit(self.image_top, (self.x, self.y))
        screen.blit(self.image_bottom, (self.x, self.gap_bottom))

        
    
    