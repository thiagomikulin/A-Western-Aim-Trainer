from source.dependencies.config import pygame

class Area():
    def __init__(self, parent_surface, color, border_color, border_width, size, position):
        self.parent_surface = parent_surface
        self.color = color
        self.border_color = border_color
        self.border_width = border_width
        self.border_size = (size[0] * parent_surface.size[0], size[1] * parent_surface.size[1])
        self.size = (self.border_size[0] - self.border_width, self.border_size[1] - self.border_width)
        self.position = (position[0] * parent_surface.size[0], position[1] * parent_surface.size[1])

        self.border = pygame.Surface(self.border_size)
        self.image = pygame.Surface(self.size)
        self.rect = self.border.get_rect()
        self.rect.x = self.position[0]
        self.rect.y = self.position[1]
        
        self.border.fill(self.border_color)
        self.image.fill(self.color)

    def update(self):
        self.parent_surface.blit(self.border, (self.rect.x, self.rect.y))
        self.parent_surface.blit(self.image, (self.position[0] + self.border_width, self.position[1] + self.border_width))

    def mouse_colidiu(self,x,y):
        return self.rect.collidepoint(x,y)
