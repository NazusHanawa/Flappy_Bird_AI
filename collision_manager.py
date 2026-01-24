
class CollisionManager:
    def __init__(self, pipe_manager, population):
        self.pipe_manager = pipe_manager
        self.population = population
        
    def update(self):
        for pipe in self.pipe_manager.pipes:
            for bird in self.population.birds:
                if self._is_colliding(pipe, bird):
                    self.population.mark_bird_as_dead(bird)
                
    def _is_colliding(self, pipe, bird):
        if not(-bird.width <= bird.x - pipe.x <= pipe.width):
            return False
        
        if pipe.gap_top <= bird.y <= pipe.gap_bottom - bird.height:
            return False
        
        return True
        