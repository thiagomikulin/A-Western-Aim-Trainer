
from source.dependencies.config import pygame, colors

class Div(pygame.Surface):
    def __init__(self, parent_surface, title, position:tuple[float,float], size:tuple[float,float]):
        self.parent_surface = parent_surface
        self.title = title
        self.position = (self.parent_surface.width * position[0], self.parent_surface.height * position[1])
        self.size = (self.parent_surface.width * size[0], self.parent_surface.height * size[1])
        super().__init__(self.size, pygame.SRCALPHA)
        self.fill((0,0,0,0))
        self.elements = {}

    def __str__(self):
        return self.title

    def update(self):
        self.parent_surface.surf.blit(self, self.position)
        for element in self.elements.values():
            element.update()