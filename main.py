from Code.config import pygame, fps
from Code.screen_manager import ScreenManager

pygame.init()

screen_manager = ScreenManager((700,700), 'A Western Aim Trainer', "./Art/menu.json", "./Art/game.json", './Art/Cursor.png')
clock = pygame.time.Clock()

while screen_manager.running:

    screen_manager.update()

    for event in pygame.event.get():
        screen_manager.event_handler(event)
            

    pygame.display.update()
    clock.tick(fps)