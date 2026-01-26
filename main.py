from components.flappy_bird import GameFlappyBird
from components.pipe_manager import PipeManager
from components.population import Population
from components.collision_manager import CollisionManager
from components.score_manager import ScoreManager
from components.bird_vision import BirdVision
from components.game_over_manager import GameOverManager

from config import *


if __name__ == "__main__":
    pipe_manager = PipeManager(WIDTH, 0, PIPES_DISTANCE, PIPE_WIDTH, HEIGHT, PIPE_SPEED, PIPE_GAP_SIZE, 0)
    
    bird_vision = BirdVision(pipe_manager, BIRD_SPAWN_X)
    population = Population(TOTAL_BIRDS, BIRD_SPAWN_X, BIRD_SPAWN_Y, BIRD_WIDTH, BIRD_HEIGHT, bird_vision)
    
    collision_manager = CollisionManager(pipe_manager, population, SKY_POS, GROUND_POS)
    score_manager = ScoreManager(pipe_manager, population)
    game_over_manager = GameOverManager(pipe_manager, population, score_manager, collision_manager, bird_vision)
    
    game = GameFlappyBird(
        WIDTH, HEIGHT, FPS_LIMIT, GAME_SPEED,
        pipe_manager,
        population,
        collision_manager,
        score_manager,
        bird_vision,
        game_over_manager
    )
    
    game.start()  