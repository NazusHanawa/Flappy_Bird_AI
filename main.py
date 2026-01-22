from flappy_bird import GameFlappyBird
from bird import Bird
from background import Background

# CONFIG
FPS_LIMIT = 60
WIDTH = 1000
HEIGHT = 600

PIPE_TIME = 2
PIPE_GAP_SIZE = 150
PIPE_WIDTH = 100

if __name__ == "__main__":
    game = GameFlappyBird(WIDTH, HEIGHT, FPS_LIMIT, PIPE_WIDTH, PIPE_TIME, PIPE_GAP_SIZE)
    
    bird1 = Bird(25, 25, 60, 40, "assets/Game Objects/yellowbird-upflap.png")
    bird2 = Bird(25, 150, 60, 40, "assets/Game Objects/yellowbird-upflap.png")
    game.birds.append(bird1)
    game.birds.append(bird2)

    background = Background(0, 0, WIDTH, HEIGHT, "assets/Game Objects/background.png", 0.1)
    game.background = background
    
    game.start()