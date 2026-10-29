from source.dependencies.config import pygame
from source.interface.image import Image

class Cursor(Image):
    def __init__(self, window, image, position: tuple[int, int], size:tuple[int, int]):
        super().__init__(window, image, position, size)
        pygame.mouse.set_visible(False)

    def update(self):
        x_mouse, y_mouse = pygame.mouse.get_pos()
        self.rect.x = x_mouse - self.width // 2
        self.rect.y = y_mouse - self.height // 2
        super().update()