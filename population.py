import random

from bird import Bird

class Population:
    def __init__(self, size, bird_spawn_x, bird_spawn_y, bird_width, bird_height, sky, ground):
        self.bird_spawn_x = bird_spawn_x
        self.bird_spawn_y = bird_spawn_y
        self.bird_width = bird_width
        self.bird_height = bird_height
        self.sky = sky
        self.ground = ground
        
        self.size = size
        self.birds = []
        self.dead_birds = []
        self._generate_birds()
        
    def update(self, dt, flap):
        for bird_i, bird in enumerate(self.birds):
            bird.update(dt, self.sky, self.ground, flap)
                
    def draw(self, screen):
        for bird in self.birds:
            bird.draw(screen)
            
    def mark_bird_as_dead(self, bird):
        bird_index = self.birds.index(bird)
        dead_bird = self.birds.pop(bird_index)
        self.dead_birds.append(dead_bird)
            
    def _generate_birds(self):
        for _ in range(self.size):
            color = (random.randint(50, 255), random.randint(50, 255), random.randint(50, 255))
            y_variation = random.randint(-50, 50)
            
            new_bird = Bird(
                self.bird_spawn_x,
                self.bird_spawn_y + y_variation,
                self.bird_width,
                self.bird_height,
                color
            )
            self.birds.append(new_bird)