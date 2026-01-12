from core.game import get_game
from core.scene_manager import get_scene_manager

from scenes.circle import DrawCircleScene
from scenes.square import DrawSquareScene


if __name__ == "__main__":
    game = get_game()
    scene_manager = get_scene_manager()

    scene_manager.register("DrawCircle", DrawCircleScene)
    scene_manager.register("DrawSquare", DrawSquareScene)

    scene_manager.load("DrawCircle")

    game.start()

