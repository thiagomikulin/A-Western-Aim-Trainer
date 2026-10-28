from Code.config import pygame, json, apply_config
from Code.menu import Menu, Score
from Code.game import Game
from Code.interface import Cursor
from Code.DBProxy import DBProxy

class ScreenManager():
    def __init__(self, size: tuple[int, int], fps, title: str, configfile:str, menufile:str, gamefile:str, dbfile:str, cursor_image:str):
        self.screen = pygame.display.set_mode(size)
        self.width = self.screen.get_width()
        self.height = self.screen.get_height()
        self.running = True
        self.fps = fps
        pygame.display.set_caption(title)
        self.menufile = menufile
        self.gamefile = gamefile
        self.configfile = configfile
        self.dbproxy = DBProxy(dbfile)
        self.current = 'Main'
        self.menus = {}
        self.levels = {}
        self.pre_load()

        #Complementares - mouse
        self.cursor = Cursor(self.screen, cursor_image, (0,0), (self.width // 10, self.height // 10))
        

    def pre_load(self):
        '''
        Método responsável pelo carregamento do arquivo json, para carregar os conteúdos dos níveis
        '''
        with open(self.menufile) as file:
            content = json.load(file)
            for menu, value in content.items():
                self.add_menu(menu, value)
        with open(self.gamefile) as file:
            content = json.load(file)
            for level, value in content.items():
                self.add_level(level, value)
        
    def add_menu(self, menu, content):
        '''
        Método responsável por adicionar os menus à lista de menus, iterando sobre a lista retornada na função pre_load
        '''

        #Validação de existência de título
        if 'Title' in content:
            title = content['Title']
        else:
            title = 'No'

        #Validação de existência de background
        if "Background" in content:
            bg = content["Background"]
        else:
            bg = 'No'

        #Validação de existência de layout
        if 'Layout' in content:
            layout = content['Layout']
        else:
            layout = 'No'

        #Validação de existência de parâmetro de retorno
        if "Return" in content:
            retorno = content['Return']
        else:
            retorno = 'No'

        #Validação de existência de botões
        if "Buttons" in content:
            buttons = content["Buttons"]
        else:
            buttons = []


        #Validação de existência de inputs
        if "Inputs" in content:
            inputs = content["Inputs"]
        else:
            inputs = []

        #Validação de existência de colunas
        if "Columns" in content:
            columns = content["Columns"]
        else:
            columns = []

        #Adição efetiva na lista
        if menu == 'Score':
            print('Registrou score')
            self.menus[menu] = Score(
                menu,
                self,
                title,
                bg,
                layout,
                retorno,
                buttons,
                inputs,
                columns
            )
        else:
            self.menus[menu] = Menu(
                menu,
                self,
                title,
                bg,
                layout,
                retorno,
                buttons,
                inputs,
                columns
            )

    def add_level(self, level, content):
        '''
        Método responsável por adicionar às fases à lista de levels, iterando sobre a lista retornada na função pre_load
        '''

        self.levels[level] = Game(
            self,
            content['Background'],
            content['Positions']
        )

    def update(self):
        '''
        Método responsável por chamar os updates correspondentes de cada fase e/ou menu & a posição do cursor do mouse
        São separados em listas à parte, para melhor controle do que é uma fase, e  o que é um menu
        Se começar a confundir, é possível colocar ambos no mesmo dicionário (EX: telas)
        '''

        if self.current in self.menus:
            self.menus[self.current].update()
        elif self.current in self.levels:
            self.levels[self.current].update()

        self.cursor.update()

    def event_handler(self, event):
        '''
        Método responsável por responder aos eventos que ocorrerem na janela do jogo
        '''

        #QUIT
        if event.type == pygame.QUIT:
            self.running = False

        #Botões do mouse
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                print('Botão Esquerdo')
                x,y = event.pos
                if self.current in self.menus:
                    self.menus[self.current].click(x,y)
                elif self.current in self.levels:
                    self.levels[self.current].shoot(x,y)

        #Teclas do teclado
        if event.type == pygame.KEYDOWN:

            #Pausar jogo
            if event.key == pygame.K_ESCAPE and self.current in self.levels:
                self.levels[self.current].pause()

            #Recarga da arma
            elif event.key == pygame.K_r and self.current in self.levels:
                self.levels[self.current].reload_weapon()
            
            #Registros da tela de score
            elif self.current == 'Score' and self.menus[self.current].enable_edit:
                if event.key == pygame.K_RETURN:
                    self.menus['Score'].save_score()
                elif event.key == pygame.K_BACKSPACE:
                    self.menus['Score'].p_name = self.menus['Score'].p_name[:-1]
                else:
                    self.menus['Score'].p_name += event.unicode
                    print(self.menus['Score'].p_name)

        

    def trocar_tela(self, nova_tela):
        #se for sair, running falso
        if nova_tela == 'Quit':
            self.running = False
        #se a nova tela for de jogo, zera pontos e tempo
        if nova_tela in self.levels:
            self.levels[nova_tela].start()
        if nova_tela == 'Score':
            self.menus['Score'].load_score()
        
        
        self.past = str(self.current)
        self.current = nova_tela

    def score(self, points, time, level):
        self.menus['Score'].score(points, time, level)

    def reload_sm(self, fps, screen_size):
        self.screen = pygame.display.set_mode(screen_size)
        self.width = self.screen.get_width()
        self.height = self.screen.get_height()
        self.fps = fps
        apply_config(self.configfile, fps, screen_size)
