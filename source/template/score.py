from source.template.menu import Menu
from source.dependencies.config import datetime

class Score(Menu):
    def __init__(self, screen_manager, title, background, elements, previous):
        super().__init__(screen_manager, title, background, elements, previous)
        self.enable_edit = False
        self.p_name = ''
        self.p_points = 0
        self.p_time = 0
        self.p_level = ''

    def score(self, points, time, level):
        '''
        A ideia será, ao transicionar para a tela de score, permitir que o jogador coloque o nome dele na entrada de sua pontuação
        Para isso, serão capturadas as teclas que o jogador pressionará, permitindo um espaço de 10 caracteres

        '''
        self.enable_edit = True
        self.p_points = points
        self.p_time = time
        self.p_level = level
        print(f'O jogador marcou {points} pontos em {time} tempo na fase {level}')

    def save_score(self):
        dict_score = {
            "name":self.p_name,
            "map":self.p_level,
            "time":self.p_time,
            "points":self.p_points,
            "date":datetime.datetime.today().strftime('%Y-%m-%d')
        }
        self.screen_manager.dbproxy.save(dict_score)

    def load_score(self):
        self.scorelist = self.screen_manager.dbproxy.retrieve()
        print(self.scorelist)