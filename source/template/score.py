from source.interface.scoreline import ScoreLine
from source.template.menu import Menu
from source.dependencies.config import datetime

class Score(Menu):
    def __init__(self, screen_manager, title, background, elements, previous):
        super().__init__(screen_manager, title, background, elements, previous)
        self.enable_edit = False
        self.score_list = []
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
        self.p_name = ''
        self.p_points = points
        self.p_time = time
        self.p_level = level
        self.dict_score = {
            'id':-1,
            'name':'', 
            'map':self.p_level, 
            'time':self.p_time, 
            'points': self.p_points, 
            'date':datetime.datetime.today().strftime('%Y-%m-%d')
        }
        print(f'O jogador marcou {points} pontos em {time} tempo na fase {level}')

    def save_score(self):
        dict_score = {
            "name":self.p_name,
            "map":self.p_level,
            "time":self.p_time,
            "points":self.p_points,
            "date":datetime.datetime.today().strftime('%Y-%m-%d')
        }
        self.sm.dbproxy.save(dict_score)

    def load_score(self):
        self.score_list = self.sm.dbproxy.retrieve()
        if self.enable_edit:
            self.score_list.append(self.dict_score)
            self.score_list = sorted(self.score_list, key=lambda d:d['time'])
            print(self.score_list)
        else:
            #se o jogador não salvou o nome, apaga da lista
            index = next((i for i, score in enumerate(self.score_list) if score['id'] == -1), None)
            if index:
                self.score_list.pop(index)
        self.load_elements()


    def load_elements(self):
        for score in range(0, len(self.score_list)):
            self.elements['Scores'].elements[self.score_list[score]['id']] = ScoreLine(
                parent_surface=self.elements['Scores'],
                score_dict = self.score_list[score],
                position=self.elements_list['Scores']['Elements']['scoreline']['Position'],
                size=self.elements_list['Scores']['Elements']['scoreline']['Size'],
                increase=self.elements_list['Scores']['Elements']['scoreline']['Increase'],
                index=score
            )
            print(self.elements['Scores'].elements)
        self.elements['Scores'].check_elements_end()

    def remove_letter(self):
        self.p_name = self.p_name[:-1]
        self.elements['Scores'].elements[-1].score['name'].new_text = self.p_name


    def add_letter(self, letter):
        self.p_name += letter
        self.elements['Scores'].elements[-1].score['name'].new_text = self.p_name
