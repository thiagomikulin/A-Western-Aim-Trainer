from source.dependencies.config import pygame
from source.interface.image import Image

class Enemy(Image):
    def __init__(self, parent_surface, image, position, size):
        super().__init__(parent_surface, image, position, size)
        self.image = pygame.transform.scale(pygame.image.load(image), (size[0] * self.parent_surface.width, size[1] * self.parent_surface.height))
        self.rect = self.image.get_rect()
        self.rect.x = position[0] * self.parent_surface.width
        self.rect.y = position[1] * self.parent_surface.height

class Cover(Image):
    def __init__(self, window, image, position, size):
        super().__init__(window, image, position, size)
        self.image = pygame.transform.scale(pygame.image.load(image), (size[0] * self.window.get_width(), size[1] * self.window.get_height()))
        self.rect.x = position[0] * self.window.get_width()
        self.rect.y = position[1] * self.window.get_height()

    def update(self):
        self.window.blit(self.image)
