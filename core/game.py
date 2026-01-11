import pygame

from scenes.base import BaseScene
from .config import config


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

            self.scene.run()

            pygame.display.flip()

            self.dt = self.clock.tick(config.fps) / 1000

        self.close()
    
    def load_scene(self, scene: BaseScene):
        if scene is None:
            self.running = False
        self.scene = scene

    def close(self):
        pygame.quit()

game = Game()
