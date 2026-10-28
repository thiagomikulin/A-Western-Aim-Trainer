from Code.config import pygame, colors


class Image():
    '''
    Classe destinada à exibição, sem interação direta com os clicks do jogador
    '''
    def __init__(self, window, image, position: tuple[int, int], size:tuple[int, int]):
        self.window = window
        self.image = pygame.transform.scale(pygame.image.load(image), size)
        self.width = self.image.get_width()
        self.height = self.image.get_height()
        self.rect = self.image.get_rect()
        self.rect.x = position[0]
        self.rect.y = position[1]

    def update(self):
        self.window.blit(self.image, (self.rect.x, self.rect.y))
    
    def mouse_colidiu(self,x,y):
        return self.rect.collidepoint(x,y)

#---------------------------------------------------------------------

class Button(Image):
    '''
    Classe destinada à interação com o jogador, através do retorno do método mouse_colidiu
    '''

    def __init__(self, window, image, position: tuple[int, int], size:tuple[int, int]):
        super().__init__(window, image, position, size)

#---------------------------------------------------------------------

class Cursor(Image):
    def __init__(self, window, image, position: tuple[int, int], size:tuple[int, int]):
        super().__init__(window, image, position, size)
        pygame.mouse.set_visible(False)

    def update(self):
        x_mouse, y_mouse = pygame.mouse.get_pos()
        self.rect.x = x_mouse - self.width // 2
        self.rect.y = y_mouse - self.height // 2
        super().update()

#---------------------------------------------------------------------

class Text():
    def __init__(self, window, text, text_size, text_color, position: tuple[int,int]):
        self.window = window
        self.text_size = text_size
        self.text_color = text_color
        self.text = text
        self.label = pygame.font.Font('./Art/Font/Minecraft.ttf', text_size).render(text, True, text_color)
        self.position = position

    def update(self, new_text=''):
        if self.text != new_text and new_text != '':
            self.text = new_text
            self.label = pygame.font.Font('./Art/Font/Minecraft.ttf', self.text_size).render(self.text, True, self.text_color)
        self.window.blit(self.label, self.position)

#---------------------------------------------------------------------

class Area():
    def __init__(self, window, color, border_color, border_width, size, position):
        self.window = window
        self.color = color
        self.border_color = border_color
        self.border_width = border_width
        self.size = size
        self.position = position
        self.image = pygame.Surface((size[0] - border_width, size[1] - border_width))
        self.border = pygame.Surface(size)
        self.border.fill(self.border_color)
        self.image.fill(self.color)

    def update(self):
        self.window.blit(self.border, self.position)
        self.window.blit(self.image, (self.position[0] + self.border_width, self.position[1] + self.border_width))


#---------------------------------------------------------------------

class AreaText(Area):
    def __init__(self, window, color, border_color, border_width, size, position, text, text_size, text_color):
        super().__init__(window, color, border_color, border_width, size, position)
        self.text = Text(window, text, text_size, text_color, (self.position[0] + (self.size[0] // 6), self.position[1] + (self.size[1] // 6)))

    def update(self):
        super().update()
        self.text.update(self.text.text)

#---------------------------------------------------------------------

class Input():
    def __init__(self, window, c_input:str, options:list, size:tuple[int, int], position):
        self.window = window
        self.c_input = c_input
        self.text = c_input.upper().split('_')
        self.text = ' '.join(self.text)
        self.size = size
        self.half_size = (self.size[0] // 2, self.size[1] // 2)
        self.position = position
        self.label = AreaText(window, colors['orange'], colors['dark_orange'], 3, self.size, self.position, self.text, 50, colors['black'] )
        self.options = options

    def update(self):
        self.label.update()