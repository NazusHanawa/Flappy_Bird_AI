
class CollisionManager:
    def __init__(self, pipe_manager, population, sky, ground):
        self.pipe_manager = pipe_manager
        self.population = population
        self.sky = sky
        self.ground = ground
        
        self.next_pipe = self.pipe_manager.pipes[0]
        self.next_pipe.color = (100, 0, 0)
        
    def update(self):
        if self._pipe_passed():
            self._update_next_pipe()
        
        total_birds = len(self.population.birds)
        for bird_i, bird in enumerate(self.population.birds[::-1]):
            if self._is_colliding(self.next_pipe, bird):
                self.population.mark_bird_as_dead(total_birds - bird_i - 1)
                continue
            
            if bird.y <= self.sky:
                self.population.mark_bird_as_dead(total_birds - bird_i - 1)
                continue
            
            if bird.y >= self.ground:
                self.population.mark_bird_as_dead(total_birds - bird_i - 1)
                continue
            
    def reset(self):
        self.next_pipe.color = (100, 100, 100)
        
        self.next_pipe = self.pipe_manager.pipes[0]
        self.next_pipe.color = (100, 0, 0)
                
    def _is_colliding(self, pipe, bird):
        if -bird.width <= bird.x - pipe.x <= pipe.width:
            if not(pipe.gap_top <= bird.y <= pipe.gap_bottom - bird.height):
                return True

        return False
    
    def _pipe_passed(self):
        pipe_mid = self.next_pipe.x + self.next_pipe.width
        if pipe_mid <= self.population.bird_spawn_x:
            return True
        
        return False
    
    def _update_next_pipe(self):
        self.next_pipe.color = (100, 100, 100)
        index = self.pipe_manager.pipes.index(self.next_pipe)
        self.next_pipe = self.pipe_manager.pipes[index + 1]
        self.next_pipe.color = (100, 0, 0)