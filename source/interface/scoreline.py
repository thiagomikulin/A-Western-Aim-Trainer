
#TODO implement to load the scores
from source.interface.areatext import AreaText
from source.dependencies.config import colors

class ScoreLine():
    def __init__(self, parent_surface, score_dict, position, size, increase, index):
        self.parent_surface = parent_surface
        self.score_dict = score_dict
        self.index=index
        self.size=size
        #size = (size[0] * self.parent_surface.size[0], size[1] * self.parent_surface.size[1])
        self.position = (size[0], size[1]*index)
        #self.position = ((position[0] * self.parent_surface.size[0])+(increase[0]*self.parent_surface.size[0]*index), (position[1] * self.parent_surface.size[1])*(increase[1]*self.parent_surface.size[0]*index))
        self.score = {}
        print('index', self.index)
        print('posição',self.position)
        print('tamanho',self.size)
        self.create_score()
    
    def create_score(self):
        for column, value in self.score_dict.items():
            #TODO find out why the scores are not loading
            area = AreaText(
                parent_surface=self.parent_surface,
                color=colors['white'],
                border_color=colors['gray'],
                border_width=2,
                size=(self.size[0] / len(self.score_dict), self.size[1]),
                position=(self.position[0], self.position[1]),
                text=str(value),
                text_size=20,
                text_color=colors['black']
            )
            self.score[column] = area

    def update(self):
        for scores in self.score.values():
            scores.update()

    def mouse_colidiu(self,x,y):
        pass