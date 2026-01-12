import pygame

from .scene_manager import get_current_scene
from .config import config


_game = None

class Game():
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode(config.resolution)
        self.clock = pygame.time.Clock()
        self.running = True
        self.dt = 0

    def start(self):
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

            self.screen.fill("pink")
            
            scene = get_current_scene()
            if scene is not None:
                scene.run()

            pygame.display.flip()

            self.dt = self.clock.tick(config.fps) / 1000

        self.close()

    def close(self):
        pygame.quit()

def get_game() -> Game:
    global _game
    if _game is None:
        _game = Game()
    return _game

