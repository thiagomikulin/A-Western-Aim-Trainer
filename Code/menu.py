from Code.config import pygame, colors, fps
from Code.interface import Button, Text, Image

class Menu():
    def __init__(self, name, screen_manager, title, image, layout, retorno, buttons: dict, inputs: list, columns:list):
        self.name = name
        self.screen_manager = screen_manager
        self.window = self.screen_manager.screen
        self.title = title
        self.background = image
        self.layout = layout.split(' & ')
        self.retorno = retorno
        self.buttons = buttons
        self.w_buttons = {}
        self.inputs = inputs
        self.columns = columns
        self.load_items()
        self.can_click = False
        self.enable_edit = False
        self.delay_click = fps // 2#pausa de 0.5 seg
        self.timer_click = 0

    def load_items(self):

        #---------------
        #Background

        if self.background != 'No':
            self.w_background = pygame.transform.scale(pygame.image.load(self.background),(self.window.get_width(), self.window.get_height()))
        else:
            self.w_background = pygame.transform.scale(pygame.image.load('./Art/Backgrounds/default.jpg'),(self.window.get_width(), self.window.get_height()))

        #---------------
        #Título

        if self.title != 'No':

            #Organização do posicionamento do título, de acordo com o layout
            layout_title = self.layout[0].split(' ')
            if layout_title[0] == 'Top':
                pos_y = self.window.get_height() // 10
            else:
                pos_y = 0

            if layout_title[1] == 'Left':
                pos_x = self.window.get_width() // 10
                pos_retorno_x = self.window.get_width() // 2 + self.window.get_width() // 4
            elif layout_title[1] == 'Middle':
                pos_x = self.window.get_width() // 2 - (11*len(self.title)) // 2
                pos_retorno_x = self.window.get_width() // 10
            elif layout_title[1] == 'Right':
                pos_x = (self.window.get_width() // 2 + self.window.get_width() // 4) - ((11*len(self.title)) // 2)
                pos_retorno_x = self.window.get_width() // 10
            
            self.w_title = Image(self.window, self.title, (pos_x, pos_y), (self.window.get_width() // 5, self.window.get_height() // 10))

        #---------------
        #Retorno

        if self.retorno != 'No':
            pos_retorno_y = self.window.get_height() // 10
            size = (self.window.get_width() // 20, self.window.get_height() // 30)
            self.w_retorno = Button(self.window, './Art/Buttons/Return.png', (pos_retorno_x, pos_retorno_y),size)

        #---------------
        #Layout

        if self.layout[1] == 'TopDown Buttons':
            pos_botao_x = self.window.get_width() // 2 + self.window.get_width() // 4
            first_pos_botao_x = int(pos_botao_x)
            aumento_x = 200
            pos_botao_y = self.window.get_height() // 6
            aumento_y = self.window.get_height() // 8
            size_button = (self.window.get_width() // 6, aumento_y - 5)
        elif self.layout[1] == 'Spread Buttons':
            pos_botao_x = self.window.get_width() // 20
            first_pos_botao_x = int(pos_botao_x)
            aumento_x = self.window.get_width() // 20
            pos_botao_y = self.window.get_height() // 6
            aumento_y = self.window.get_height() // 2.5
            size_button = (self.window.get_width() // 2.5, aumento_y - 20)

        #TODO configure these layouts and button positions
        elif self.layout[1] == 'Text + Space':
            pos_botao_x = 0
            aumento_x = 0
            pos_botao_y = 0
            aumento_y = 0
            size_button = (0,0)
        elif self.layout[1] == 'Columns':
            pos_botao_x = 0
            aumento_x = 0
            pos_botao_y = 0
            aumento_y = 0
            size_button = (0,0)
        else:
            pos_botao_x = 0
            aumento_x = 0
            pos_botao_y = 0
            aumento_y = 0
            size_button = (0,0)

        #---------------
        #Botões

        if len(self.buttons) > 0:
            for button_title, button in self.buttons.items():
                self.w_buttons[button_title] = Button(self.window, button, (pos_botao_x, pos_botao_y), size_button)
                pos_botao_x += aumento_x + size_button[0]
                if pos_botao_x + size_button[0] > self.window.get_width():
                    pos_botao_x = int(first_pos_botao_x)
                    pos_botao_y += aumento_y
                

    def update(self):

        self.window.blit(self.w_background, (0,0))
        if self.title != 'No':
            self.w_title.update()
        if self.retorno != 'No':
            self.w_retorno.update()
        if len(self.buttons) > 0:
            for botao in self.w_buttons.values():
                botao.update()

    def click(self, x, y):

        if self.retorno != 'No':
            if self.w_retorno.mouse_colidiu(x,y):
                print(self.retorno)
                self.screen_manager.trocar_tela(self.retorno)
        if len(self.buttons) > 0:
            for title, button in self.w_buttons.items():
                if button.mouse_colidiu(x,y):
                    self.screen_manager.trocar_tela(title)

    def score(self, points, time):
        self.enable_edit = True
        print(f'O jogador marcou {points} pontos em {time} tempo')


