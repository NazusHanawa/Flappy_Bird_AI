import random

from components.bird import Bird

class Population:
    def __init__(self, size, bird_spawn_x, bird_spawn_y, bird_width, bird_height, sky, ground, bird_vision):
        self.bird_spawn_x = bird_spawn_x
        self.bird_spawn_y = bird_spawn_y
        self.bird_width = bird_width
        self.bird_height = bird_height
        self.sky = sky
        self.ground = ground
        self.bird_vision = bird_vision
        self.generation = 0
        
        self.size = size
        self.birds = []
        self.dead_birds = []
        self._generate_birds()
        
    def update(self, dt):
        self.bird_vision.update()
        for bird in self.birds:
            bird.update(dt)
                
    def draw(self, screen):
        for bird in self.birds:
            bird.draw(screen)
            
    def mark_bird_as_dead(self, bird_i):
        dead_bird = self.birds.pop(bird_i)
        self.dead_birds.append(dead_bird)
        
    def extinct(self):
        if len(self.birds) == 0:
            return True
        return False
    
    def next_generation(self):
        best_bird = self.dead_birds.pop(-1)
        best_brain = best_bird.brain.clone(0)
        
        for bird in self.dead_birds:
            bird.brain = best_brain.clone()
        
        self.birds = self.dead_birds.copy()
        self.birds.append(best_bird)
        self.dead_birds = []
        
        self.generation += 1
    
    def _generate_birds(self):
        for _ in range(self.size):
            color = (random.randint(50, 255), random.randint(50, 255), random.randint(50, 255))
            y_variation = random.randint(-100, 100)
            
            new_bird = Bird(
                self.bird_spawn_x,
                self.bird_spawn_y + y_variation,
                self.bird_width,
                self.bird_height,
                color,
                self.sky,
                self.ground,
                self.bird_vision
            )
            self.birds.append(new_bird)