from Code.config import pygame
from Code.interface import Image

class Enemy(Image):
    def __init__(self, window, image, position, size):
        super().__init__(window, image, position, size)
        self.image = pygame.transform.scale(pygame.image.load(image), (size[0] * self.window.get_width(), size[1] * self.window.get_height()))
        self.rect = self.image.get_rect()
        self.rect.x = position[0] * self.window.get_width()
        self.rect.y = position[1] * self.window.get_height()

    def mouse_colidiu(self,x,y):
        return self.rect.collidepoint(x,y)

class Cover(Image):
    def __init__(self, window, image, position, size):
        super().__init__(window, image, position, size)
        self.image = pygame.transform.scale(pygame.image.load(image), (size[0] * self.window.get_width(), size[1] * self.window.get_height()))
        self.rect.x = position[0] * self.window.get_width()
        self.rect.y = position[1] * self.window.get_height()

    def update(self):
        self.window.blit(self.image)
