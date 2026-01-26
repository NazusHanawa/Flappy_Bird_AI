
class GameOverManager:
    def __init__(self, pipe_manager, population, score_manager, collision_manager, bird_vision):
        self.pipe_manager = pipe_manager
        self.population = population
        self.score_manager = score_manager
        self.collision_manager = collision_manager
        self.bird_vision = bird_vision
        
    def update(self):
        if self._is_game_over():
            print(f"GENERATION {self.population.generation}")
            self.pipe_manager.reset()
            self.score_manager.reset()
            self.collision_manager.reset()
            self.bird_vision.reset()
            self.population.next_generation()
        
    def _is_game_over(self):
        if self.population.birds:
            return False
        
        return True