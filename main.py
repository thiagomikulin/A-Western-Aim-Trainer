from Code.config import pygame, json
from Code.screen_manager import ScreenManager

pygame.init()



with open('./Art/config.json') as configfile:
    content = json.load(configfile)
    fps = content['fps']
    screen_size = content['screen_size']

screen_manager = ScreenManager(screen_size, fps, 'A Western Aim Trainer', './Art/config.json',"./Art/menu.json", "./Art/game.json", "./Art/DB.db", './Art/Cursor.png')
clock = pygame.time.Clock()

while screen_manager.running:

    screen_manager.update()

    for event in pygame.event.get():
        screen_manager.event_handler(event)
            
    pygame.display.update()
    clock.tick(screen_manager.fps)