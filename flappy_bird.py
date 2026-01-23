import random
import time
import pygame
pygame.init()

from pipe import DoublePipe

class GameFlappyBird:
    def __init__(self, width, height, fps_limit, game_speed):
        self.width = width
        self.height = height
        self.screen = pygame.display.set_mode((width, height))
        
        self.fps_limit = fps_limit
        self.clock = pygame.time.Clock()
        self.dt = 0
        self.game_speed = game_speed
        
        self.total_birds = 1
        self.bird_x = 200
        self.bird_width = 32
        self.birds = []
        
        self.pipes_distance = 200
        self.pipes = []
        self.next_pipe = None
        
        self.score = 0
    
    def start(self):
        self._generate_pipes()
        self.main_loop()
    
    def main_loop(self):
        while True:
            self.update(self.dt)
            self.draw()
            self.dt = self.clock.tick(self.fps_limit) / 1000 * self.game_speed
    
    def update(self, dt):
        flap = False
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
                
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    flap = True
                    
            elif event.type == pygame.KEYUP:
                if event.key == pygame.K_SPACE:
                    flap = False
        
        self._pipe_update()
        self._bird_update(flap)
        
        self._pipe_bird_collision()
        self._update_score()
        
    def draw(self):
        screen = self.screen
        screen.fill("#000000")

        # Pipes
        for pipe in self.pipes:
            pipe.draw(self.screen)
        
        # Birds
        for bird in self.birds:
            bird.draw(self.screen)
        
        pygame.display.flip()

    def _generate_pipes(self):
        pipe_width = 100
        pipe_gap_size = 200
        
        total_pipes = self.width // (self.pipes_distance + pipe_width) + 1
        
        for i in range(total_pipes):
            pipe_gap_top = random.randint(0, self.height - pipe_gap_size)
        
            pipe = DoublePipe(
                self.width + i*(pipe_width + self.pipes_distance), 
                0,
                pipe_width, 
                self.height,
                pipe_gap_size,
                pipe_gap_top
            )
            self.pipes.append(pipe)
            
        self.next_pipe = self.pipes[0]
            
    def _pipe_update(self):
        for pipe in self.pipes:
            pipe.update(self.dt)
        
        first_pipe = self.pipes[0]
        last_pipe = self.pipes[-1]
        if first_pipe.x + first_pipe.width < 0:
            first_pipe.x = last_pipe.x + self.pipes_distance + first_pipe.width
            first_pipe.randomize_gap_position()
            self.pipes = self.pipes[1:] + [first_pipe]
            
        self._next_pipe_update()
            
    def _bird_update(self, flap):
        for bird_i, bird in enumerate(self.birds):
            bird.update(self.dt)
            
            if flap:
                bird.flap()
            
            if bird.y <= 0:
                bird.y_speed = max(0, bird.y_speed)
            elif bird.y >= self.height:
                del self.birds[bird_i]

    def _pipe_bird_collision(self):  
        pipe = self.next_pipe
        if self.bird_x + self.bird_width < pipe.x:
            return
        
        for bird_i, bird in enumerate(self.birds):
            if not(pipe.gap_top <= bird.y <= pipe.gap_bottom - bird.height):
                del self.birds[bird_i]
                self.game_speed = 0.1

    def _next_pipe_update(self):
        next_pipe = self.next_pipe
        if next_pipe.x + next_pipe.width < self.bird_x:
            self.next_pipe = self.pipes[self.pipes.index(self.next_pipe) + 1]
            self.score += 1
    
    def _update_score(self):
        pygame.display.set_caption(f"Score: {self.score}")