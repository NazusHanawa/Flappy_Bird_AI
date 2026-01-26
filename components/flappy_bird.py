import pygame
pygame.init()

class GameFlappyBird:
    def __init__(self, 
            width, height, fps_limit, game_speed,
            pipe_manager,
            population,
            collision_manager,
            score_manager,
            bird_vision,
            game_over_manager
        ):
        self.width = width
        self.height = height
        self.screen = pygame.display.set_mode((width, height))
        self.fps_limit = fps_limit
        self.clock = pygame.time.Clock()
        self.dt = 0
        self.game_speed = game_speed
        
        self.pipe_manager = pipe_manager
        self.population = population
        self.collision_manager = collision_manager
        self.score_manager = score_manager
        self.bird_vision = bird_vision
        self.game_over_manager = game_over_manager
    
    def start(self):
        self.main_loop()
    
    def main_loop(self):
        while True:
            self.update()
            self.draw()
            self.dt = self.clock.tick(self.fps_limit) / 1000 * self.game_speed
    
    def update(self):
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
        
        self.pipe_manager.update(self.dt)
        self.population.update(self.dt)
        self.collision_manager.update()
        self.score_manager.update()
        self.game_over_manager.update()
        
    def draw(self):
        screen = self.screen
        screen.fill("#000000")

        self.collision_manager.update()
        self.pipe_manager.draw(screen)
        self.population.draw(screen)
        self.bird_vision.draw(screen, self.population.birds)
        self.score_manager.draw()
        
        pygame.display.flip()

    