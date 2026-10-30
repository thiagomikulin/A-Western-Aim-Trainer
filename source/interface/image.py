from source.dependencies.config import pygame
from source.interface.div import Div

class Image():
    '''
    Classe destinada à exibição, sem interação direta com os clicks do jogador
    '''
    def __init__(self, parent_surface, image, position: tuple[int, int], size:tuple[int, int]):
        self.parent_surface = parent_surface
        self.is_in_div = type(self.parent_surface) == Div
        if self.is_in_div:
            size = (size[0] * parent_surface.size[0], size[1] * parent_surface.size[1])
            position = (position[0] * parent_surface.size[0], position[1] * parent_surface.size[1])
            print(position[0], position[1])
        else:
            size = (size[0] * parent_surface.width, size[1] * parent_surface.height)
            position = (position[0] * parent_surface.width, position[1] * parent_surface.height)

        self.image = pygame.transform.scale(pygame.image.load(image), size)
        self.width = size[0]
        self.height = size[1]
        self.rect = self.image.get_rect()
        self.rect.x = position[0]
        self.rect.y = position[1]

    def update(self):
        if self.is_in_div:
            #print(self.rect.x, self.rect.y)
            self.parent_surface.blit(self.image, (self.rect.x, self.rect.y))
        else:
            self.parent_surface.surf.blit(self.image, (self.rect.x, self.rect.y))
    
    def mouse_colidiu(self,x,y):
        return self.rect.collidepoint(x,y)
        