from source.dependencies.config import pygame, json, apply_config, load_json
from source.dependencies.DBProxy import DBProxy

from source.screen.screen import Screen

from source.interface.cursor import Cursor

from source.template import score, menu as m_menu
from source.game.game import Game

class ScreenManager():
    def __init__(self, title: str, configfile:str, menufile:str, gamefile:str, dbfile:str, cursor_image:str):
        '''
        running - loop do jogo

        configfile - arquivo com valores de fps e tamanho da tela
        fps - frames do jogo (alterado por reload_sm)
        size - tamanho da tela (alterado por reload_sm)
        
        screen - tela
        clock - tick de fps do jogo
        dbproxy - armazenamento de score do jogo

        menufile - arquivo de posição do menu
        gamefile - arquivo de posição do jogo

        current - tela atual a carregar (começa pela main - menu)

        menus - dicionário de menus a chamar (pelo nome do current)
        levels - dicionário de fases a chamar (pelo nome do current)
        '''
        self.running = True

        self.configfile = configfile
        self.fps = load_json(configfile)['fps']
        self.size = load_json(configfile)['screen_size']

        self.screen = Screen(title, self.size) #Já tem contido nele width e height, além da surface onde será feito o display
        self.clock = pygame.time.Clock()
        self.dbproxy = DBProxy(dbfile)

        self.menufile = menufile
        self.gamefile = gamefile

        self.current = 'Main' #Tela na qual o jogo será iniciado

        self.menus = {}
        self.levels = {}
        
        self.pre_load()

        #Complementares - mouse
        self.cursor = Cursor(self.screen, cursor_image, (0,0), (0.1, 0.1))
        

    def pre_load(self):
        '''
        Método responsável pelo carregamento do arquivo json, para carregar os conteúdos dos níveis
        '''
        menu_content = load_json(self.menufile)
        for menu, value in menu_content.items():
            self.add_menu(menu, value)

        game_content = load_json(self.gamefile)
        for level, value in game_content.items():
            self.add_level(level, value)
        
    def add_menu(self, menu, content):
        '''
        Método responsável por adicionar os menus à lista de menus, iterando sobre a lista retornada na função pre_load
        '''

        #Adição efetiva na lista
        if menu == 'Score':
            print('Registrou score')
            self.menus[menu] = score.Score(
                screen_manager=self,
                title=content['Title'],
                previous=content["Previous"],
                background=content['Background'],
                elements=content['Elements'],
            )
        else:
            self.menus[menu] = m_menu.Menu(
                screen_manager=self,
                title=content['Title'],
                previous=content["Previous"],
                background=content['Background'],
                elements=content['Elements']
            )
        print(f'Terminou de carregar {menu}')

    def add_level(self, level, content):
        '''
        Método responsável por adicionar às fases à lista de levels, iterando sobre a lista retornada na função pre_load
        '''

        self.levels[level] = Game(
            self,
            content['Background'],
            content['Positions']
        )
        print(f'Terminou de carregar {level}')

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

    def tick(self):
        self.clock.tick(self.fps)

    def event_handler(self, event):
        '''
        Método responsável por responder aos eventos que ocorrerem na janela do jogo
        '''

        #QUIT
        if event.type == pygame.QUIT:
            self.running = False

        #Botões do mouse
        if event.type == pygame.MOUSEBUTTONDOWN:
            x,y = event.pos
            if event.button == 1:
                print('Botão Esquerdo')
                if self.current in self.menus:
                    self.menus[self.current].click(x,y)
                elif self.current in self.levels:
                    self.levels[self.current].shoot(x,y)
            #Roll do mouse - up
            elif event.button == 4:
                if self.current in self.menus:
                    self.menus[self.current].scroll_up(x,y)
            #Roll do mouse - down
            elif event.button == 5:
                if self.current in self.menus:
                    self.menus[self.current].scroll_down(x,y)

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
                    print(self.menus['Score'].p_name)
                else:
                    self.menus['Score'].p_name += event.unicode
                    print(self.menus['Score'].p_name)

        

    def trocar_tela(self, nova_tela):
        print('ativou trocar tela')
        #se for sair, running falso
        if nova_tela == 'Quit':
            self.running = False
        #se a nova tela for de jogo, zera pontos e tempo
        print(nova_tela)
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
