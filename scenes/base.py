import pygame

class BaseScene():
    def __init__(self, screen, dt):
        self.screen = screen
        self.dt = dt 

    def run(self):
        pygame.draw.circle(self.screen, "red", pygame.Vector2(20,20), 20)

