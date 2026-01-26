import pygame

class BirdVision:
    def __init__(self, pipe_manager, bird_spawn_x):
        self.pipe_manager = pipe_manager
        self.bird_spawn_x = bird_spawn_x
        
        self.next_pipe = pipe_manager.pipes[0]
    
    def get_vision_data(self, bird):
        next_pipe = self.next_pipe
        
        front_distance = next_pipe.x - bird.x
        top_distance = bird.y - next_pipe.gap_top
        bottom_distance = next_pipe.gap_bottom - bird.y
        
        return (front_distance, top_distance, bottom_distance)
    
    def update(self):
        if self._pipe_passed():
            self._update_next_pipe()
    
    def draw(self, screen, birds):
        RED = (255, 0, 0)
        GREEN = (0, 255, 0)
        BLUE = (0, 0, 255)

        for bird in birds:
            front_dist, top_dist, bottom_dist = self.get_vision_data(bird)
            
            bird_pos = (bird.x, bird.y)
            target_front = (bird.x + front_dist, bird.y)
            target_top = (bird.x, bird.y - top_dist)
            target_bottom = (bird.x, bird.y + bottom_dist)

            pygame.draw.line(screen, RED, bird_pos, target_front, 2)
            pygame.draw.line(screen, GREEN, bird_pos, target_top, 2)
            pygame.draw.line(screen, BLUE, bird_pos, target_bottom, 2)
            
    def reset(self):
        self.next_pipe = self.pipe_manager.pipes[0]
    
    def _pipe_passed(self):
        pipe_mid = self.next_pipe.x + self.next_pipe.width
        if pipe_mid <= self.bird_spawn_x:
            return True
        
        return False
    
    def _update_next_pipe(self):
        self.next_pipe.color = (100, 100, 100)
        index = self.pipe_manager.pipes.index(self.next_pipe)
        self.next_pipe = self.pipe_manager.pipes[index + 1]
        self.next_pipe.color = (100, 0, 0)
    