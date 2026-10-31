

from source.interface.areatext import AreaText
from source.dependencies.config import colors

class ScoreLine():
    def __init__(self, parent_surface, score_dict, position, size, increase, index):
        self.parent_surface = parent_surface
        self.score_dict = score_dict
        self.index=index
        self.elements_size=size
        self.base_position = position
        self.increase = increase
        self.score = {}
        self.create_score()
    
    def create_score(self):
        column_index=0
        for column, value in self.score_dict.items():
            if column == 'id':
                score_text=self.index+1
            else:
                score_text=value

            if column == 'date':
                text_size=20
            else:
                text_size=30

            area = AreaText(
                parent_surface=self.parent_surface,
                color=colors['white'],
                border_color=colors['gray'],
                border_width=2,
                size=(self.elements_size[0], self.elements_size[1]),
                position=(self.base_position[0]+(self.increase[0]*column_index), self.base_position[1]+(self.increase[1]*self.index)), #base + (aumento*indice)
                text=str(score_text),
                text_size=text_size,
                text_color=colors['black']
            )
            self.score[column] = area
            column_index += 1

    def update(self):
        for scores in self.score.values():
            scores.update()

    def mouse_colidiu(self,x,y):
        pass