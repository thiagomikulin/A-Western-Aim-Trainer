from source.interface import area, text as m_text

class AreaText(area.Area):
    def __init__(self, parent_surface, color, border_color, border_width, size, position, text, text_size, text_color):
        super().__init__(
            parent_surface=parent_surface, 
            color=color, 
            border_color=border_color, 
            border_width=border_width,
            size=size, 
            position=position
        )
        self.text = m_text.Text(parent_surface, text, text_size, text_color, (self.position[0] + (self.size[0] // 6), self.position[1] + (self.size[1] // 6)))
        self.new_text = text

    def __str__(self):
        return 'AreaText'

    def update(self):
        super().update()

        self.text.rect.x = self.rect.x + (self.size[0] // 6)
        self.text.rect.y = self.rect.y + (self.size[1] // 6)

        self.text.update(self.new_text)
