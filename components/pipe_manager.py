from components.pipe import DoublePipe

class PipeManager:
    def __init__(self, pipe_spawn_x, pipe_spawn_y, pipes_distance, pipe_width, pipe_height, pipe_speed, pipe_gap_size, loop_x):
        self.pipe_spawn_x = pipe_spawn_x
        self.pipe_spawn_y = pipe_spawn_y
        self.pipes_distance = pipes_distance
        self.pipe_width = pipe_width
        self.pipe_height = pipe_height
        self.pipe_speed = pipe_speed
        self.pipe_gap_size = pipe_gap_size
        self.loop_x = loop_x
        
        self.pipes = []
        self._generate_pipes()
        
    def update(self, dt):
        for pipe in self.pipes:
            pipe.update(dt)
        
        first_pipe = self.pipes[0]
        last_pipe = self.pipes[-1]
        if first_pipe.x + first_pipe.width < 0:
            first_pipe.x = last_pipe.x + self.pipes_distance + first_pipe.width
            first_pipe.randomize_gap_position()
            self.pipes = self.pipes[1:] + [first_pipe]
        
    def draw(self, screen):
        for pipe in self.pipes:
            pipe.draw(screen)
            
    def reset(self):
        next_x = self.pipe_spawn_x
        for pipe in self.pipes:
            pipe.x = next_x
            pipe.randomize_gap_position()
            
            next_x += self.pipe_width + self.pipes_distance
            
    def _generate_pipes(self):
        total_pipes = self.pipe_spawn_x // (self.pipe_width + self.pipes_distance) + 2
        
        for i in range(total_pipes):
            pipe = DoublePipe(
                self.pipe_spawn_x + i*(self.pipe_width + self.pipes_distance), 
                self.pipe_spawn_y,
                self.pipe_width,
                self.pipe_height,
                self.pipe_speed,
                self.pipe_gap_size,
            )
            self.pipes.append(pipe)
            
        self.next_pipe = self.pipes[0]