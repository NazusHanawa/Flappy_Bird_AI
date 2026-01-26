import pygame

class ScoreManager:
    def __init__(self, pipe_manager, population):
        self.pipe_manager = pipe_manager
        self.population = population
        
        self.score = 0
        self.next_pipe = self.pipe_manager.pipes[0]
        
    def update(self):
        if self._pipe_passed():
            self.score += 1
            self._update_next_pipe()
    
    def draw(self):
        pygame.display.set_caption(f"Score: {self.score}")
        
    def reset(self):
        self.score = 0
        self.update()
    
    def _pipe_passed(self):
        pipe_mid = self.next_pipe.x + self.next_pipe.width / 2
        if pipe_mid <= self.population.bird_spawn_x:
            return True
        
        return False
    
    def _update_next_pipe(self):
        index = self.pipe_manager.pipes.index(self.next_pipe)
        self.next_pipe = self.pipe_manager.pipes[index + 1]
        
        