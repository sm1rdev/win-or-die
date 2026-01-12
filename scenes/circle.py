import pygame

from core.game import get_game
from core.scene_manager import get_scene_manager
from .base import BaseScene


class DrawCircleScene(BaseScene):
    def __init__(self):
        self.game = get_game()
        self.player_pos = pygame.Vector2(self.game.screen.get_width() / 2, self.game.screen.get_height() / 2)

    def run(self):
        pygame.draw.circle(self.game.screen, "red", self.player_pos, 40)

        keys = pygame.key.get_pressed()
        if keys[pygame.K_TAB]:
           get_scene_manager().load("DrawSquare")
        if keys[pygame.K_w]:
            self.player_pos.y -= 300 * self.game.dt
        if keys[pygame.K_s]:
            self.player_pos.y += 300 * self.game.dt
        if keys[pygame.K_a]:
            self.player_pos.x -= 300 * self.game.dt
        if keys[pygame.K_d]:
            self.player_pos.x += 300 * self.game.dt


