from source.dependencies.config import pygame, json
from source.screen.screen_manager import ScreenManager

pygame.init()

screen_manager = ScreenManager(
    title='A Western Aim Trainer', 
    configfile='./Art/config.json',
    menufile="./Art/menu.json", 
    gamefile="./Art/game.json", 
    dbfile="./Art/DB.db", 
    cursor_image='./Art/Cursor.png'
)
print('terminou de carregar screen_manager')
while screen_manager.running:

    screen_manager.update()

    for event in pygame.event.get():
        screen_manager.event_handler(event)
            
    pygame.display.update()
    screen_manager.tick()