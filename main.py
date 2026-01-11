from core.game import game

from scenes.base import BaseScene


if __name__ == "__main__":
    game.load_scene(BaseScene(game.screen, game.dt))
    game.start()

