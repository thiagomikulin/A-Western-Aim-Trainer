from source.dependencies.config import colors
from source.interface.areatext import AreaText

class Input():
    def __init__(self, parent_surface, c_input:str, options:list, size:tuple[int, int], position):
        self.parent_surface = parent_surface
        self.c_input = c_input
        self.text = c_input.upper().split('_')
        self.text = ' '.join(self.text)
        self.size = size
        self.half_size = (self.size[0] // 2, self.size[1] // 2)
        self.position = position
        self.label = AreaText(
            parent_surface=self.parent_surface, 
            color=colors['orange'], 
            border_color=colors['dark_orange'], 
            border_width=3, 
            size=self.size, 
            position=self.position, 
            text=self.text, 
            text_size=50, 
            text_color=colors['black'] 
        )
        self.options = options

    def __str__(self):
        return 'Input'

    def update(self):
        self.label.update()

    def mouse_colidiu(self, x,y):
        return self.label.mouse_colidiu(x,y)