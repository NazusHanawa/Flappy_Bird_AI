import random
import time
import pygame
pygame.init()

from pipe import DoublePipe

class GameFlappyBird:
    def __init__(self, width, height, fps_limit, pipe_width, pipe_time, pipe_gap_size):
        self.width = width
        self.height = height
        self.screen = pygame.display.set_mode((width, height))
        self.fps_limit = fps_limit
        self.pipe_width = pipe_width
        self.pipe_time = pipe_time
        self.pipe_gap_size = pipe_gap_size

        self.clock = pygame.time.Clock()
        self.dt = 0
        self.background = None
        self.birds = []
        self.pipes = []
        self.last_pipe_time = time.time()
        
        self.game_score = 0
        self.last_scored_pipe = None
    
    def start(self):
        self.main_loop()
    
    def main_loop(self):
        while True:
            self.update(self.dt)
            self.draw()
            self.dt = self.clock.tick(self.fps_limit) / 1000
    
    def update(self, dt):
        jump = False
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
                
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    jump = True
                    
            elif event.type == pygame.KEYUP:
                if event.key == pygame.K_SPACE:
                    jump = False
                    
        # Background
        self.background.update(self.dt)
        
        # Birds
        for bird_i, bird in enumerate(self.birds):
            bird.update(self.dt)
            if jump:
                bird.jump()
                
            if bird.y <= 0:
                bird.y_speed = max(0, bird.y_speed)
            elif bird.y >= self.height:
                del self.birds[bird_i]

        # Pipes 
        for pipe_i, pipe in enumerate(self.pipes):
            pipe.update(self.dt)
            
            if pipe.x + pipe.width <= 0:
                del self.pipes[pipe_i]
                # pipe.x = self.width
                
        if self.last_pipe_time + self.pipe_time <= time.time():
            self.last_pipe_time = time.time()
            
            random_top = random.randint(0, self.height - self.pipe_gap_size)
            random_bottom = random_top + self.pipe_gap_size
            new_pipe = DoublePipe(
                self.width, 0, self.pipe_width, self.height, random_top, random_bottom,
                "assets/Game Objects/pipe-green.png")
            
            self.pipes.append(new_pipe)

        # Bird + Pipe (Collision & Score)
        if len(self.pipes) > 0:
            pipe = self.pipes[0]
            if self.last_scored_pipe != pipe and pipe.x <= 50:
                self.last_scored_pipe = pipe
                self.game_score += 1
                pygame.display.set_caption(f"{self.game_score}")
            
            for bird_i, bird in enumerate(self.birds):
                if pipe.x - bird.width <= bird.x <= pipe.x + pipe.width:
                    if not(pipe.gap_top <= bird.y <= pipe.gap_bottom - bird.height):
                        del self.birds[bird_i]
        
    def draw(self):
        screen = self.screen
        screen.fill("#255F85")
        
        screen.blit(self.background.render())
        
        pipes_surface = pygame.surface.Surface((self.width, self.height), pygame.SRCALPHA)
        for pipe in self.pipes:
            pipe.draw(screen)
        
        birds_surface = pygame.surface.Surface((self.width, self.height), pygame.SRCALPHA)
        for bird in self.birds:
            bird.draw(screen)
        
        screen.blit(pipes_surface)
        screen.blit(birds_surface)
        
        pygame.display.flip()


    
    