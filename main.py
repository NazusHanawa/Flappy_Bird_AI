from flappy_bird import GameFlappyBird
from pipe_manager import PipeManager
from population import Population
from collision_manager import CollisionManager

from config import *


if __name__ == "__main__":
    pipe_manager = PipeManager(WIDTH, 0, PIPES_DISTANCE, PIPE_WIDTH, HEIGHT, PIPE_SPEED, PIPE_GAP_SIZE, 0)
    bird_population = Population(TOTAL_BIRDS, BIRD_SPAWN_X, BIRD_SPAWN_Y, BIRD_WIDTH, BIRD_HEIGHT, SKY_POS, GROUND_POS)
    
    collision_manager = CollisionManager(pipe_manager, bird_population)
    #score_manager = 
    
    game = GameFlappyBird(
        WIDTH, HEIGHT, FPS_LIMIT, GAME_SPEED,
        pipe_manager,
        bird_population,
        collision_manager
    )
    
    game.start()  