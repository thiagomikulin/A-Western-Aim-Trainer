from Code.config import pygame, colors



class Image():
    '''
    Classe destinada à exibição, sem interação direta com os clicks do jogador
    '''
    def __init__(self, window, image, position: tuple[int, int], size:tuple[int, int]):
        self.window = window
        self.image = pygame.transform.scale(pygame.image.load(image), size)
        self.rect = self.image.get_rect()
        self.rect.x = position[0]
        self.rect.y = position[1]

    def update(self):
        self.window.blit(self.image, (self.rect.x, self.rect.y))
    
    def mouse_colidiu(self,x,y):
        return self.rect.collidepoint(x,y)
        
class Button(Image):
    '''
    Classe destinada à interação com o jogador, através do retorno do método mouse_colidiu
    '''

    def __init__(self, window, image, position: tuple[int, int], size:tuple[int, int]):
        super().__init__(window, image, position, size)

class Cursor(Image):
    def __init__(self, window, image, position: tuple[int, int], size:tuple[int, int]):
        super().__init__(window, image, position, size)
        pygame.mouse.set_visible(False)

    #TODO fix mouse position to go in the middle (where the mouse really is)
    def update(self):
        x_mouse, y_mouse = pygame.mouse.get_pos()
        self.rect.x = x_mouse
        self.rect.y = y_mouse
        self.window.blit(self.image, (self.rect.midtop, self.rect.midleft))
        self.window.blit(self.image, (x_mouse, y_mouse))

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
