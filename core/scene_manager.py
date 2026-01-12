from scenes.base import BaseScene

_scene_manager = None

class SceneManager():
    def __init__(self):
        self.scenes: dict[str, type[BaseScene]] = {}
        self.current: BaseScene | None = None
    
    def register(self, name, scene: type[BaseScene]):
        self.scenes[name] = scene
    
    def load(self, name):
        if name not in self.scenes:
            raise ValueError(f"Scene {name} not registered.")

        self.current = self.scenes[name]()

def get_current_scene() -> BaseScene | None:
    return get_scene_manager().current


def get_scene_manager() -> SceneManager:
    global _scene_manager
    if _scene_manager is None:
        _scene_manager = SceneManager()
    return _scene_manager

