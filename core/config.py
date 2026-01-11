import configparser

class Config():
    def __init__(self):
        self.cfg = configparser.ConfigParser()
        self.cfg.read('settings.cfg')
    
    def load(self):
        video_cfg = self.cfg['VIDEO']
        self.resolution = tuple(map(int, video_cfg['resolution'].split(',')))
        self.fps = int(video_cfg['fps'])

        return self

config = Config().load()

