from source.dependencies.config import pygame

class Text():
    def __init__(self, parent_surface, text, text_size, text_color, position: tuple[int,int]):
        self.parent_surface = parent_surface
        self.is_in_div = str(self.parent_surface) == 'Div'
        self.text_size = text_size
        self.text_color = text_color
        self.text = text
        self.label = pygame.font.Font('./Art/Font/Minecraft.ttf', text_size).render(text, True, text_color)
        self.position = position
        self.rect = self.label.get_rect(topleft=position)

    def update(self, new_text=''):
        if self.text != new_text and new_text != '':
            self.text = new_text
            self.label = pygame.font.Font('./Art/Font/Minecraft.ttf', self.text_size).render(self.text, True, self.text_color)

        if self.is_in_div:
            self.parent_surface.blit(self.label, (self.rect.x, self.rect.y))
        else:
            self.parent_surface.surf.blit(self.label, (self.rect.x, self.rect.y))