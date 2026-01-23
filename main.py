from flappy_bird import GameFlappyBird
from bird import Bird
from background import Background

from config import *

if __name__ == "__main__":
    game = GameFlappyBird(WIDTH, HEIGHT, FPS_LIMIT, GAME_SPEED)
    
    bird1 = Bird(BIRD_X, BIRD_Y, BIRD_WIDTH, BIRD_HEIGHT)
    game.birds.append(bird1)
    
    game.start()