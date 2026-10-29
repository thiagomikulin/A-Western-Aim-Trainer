
from source.dependencies.config import pygame

class Screen(pygame.Surface):
    def __init__(self, title, size):
        self.surf = pygame.display.set_mode(size)
        pygame.display.set_caption(title)
        self.width = size[0]
        self.height = size[1]