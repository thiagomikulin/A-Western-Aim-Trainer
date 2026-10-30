from source.interface.image import Image

class Button(Image):
    '''
    Classe destinada à interação com o jogador, através do retorno do método mouse_colidiu
    '''

    def __init__(self, parent_surface, title, image, position: tuple[int, int], size:tuple[int, int]):
        #print(position)
        super().__init__(parent_surface, image, position, size)
        print(self.rect.y)
        self.title = title

    def __str__(self):
        return 'Button'

    def update(self):
        #print(self.parent_surface)
        super().update()

