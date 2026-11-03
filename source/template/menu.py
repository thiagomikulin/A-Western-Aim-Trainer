from source.dependencies.config import pygame, colors, fps, datetime
from source.interface.areatext import AreaText
from source.interface.button import Button
from source.interface.div import Div
from source.interface.input import Input
from source.interface.image import Image
from source.interface.scoreline import ScoreLine

class Menu():
    def __init__(self, screen_manager, title, background, elements, previous='No'):

        '''
        Esta é a classe base para sobreposição dos elementos de interface dos menus
        Os tipos de tela específicos (com posiçõies e layouts) são controlados pelas clases filhas desta

        sm - screen manager (a interface que controla a tela sendo exibida)
        screen - a tela na qual os itens serão exibidos
        title - imagem com o título da tela, que será exibido no menu (EX: se estiver em opções, aparecerá a imagem "Options")
        background - imagem de fundo
        previous - tela para a qual retornar
        elements - elementos a serem exibidos na tela (cada tela terá um tratamento diferente para cada tipo)
        w_elements - elementos configurados em classe, que serão exibidos na interface
        '''

        self.sm = screen_manager
        self.screen = self.sm.screen
        self.title = title
        self.background = background
        self.previous = previous
        self.elements_list = elements
        self.elements = {}
        self.load_items()

    def load_items(self):

        '''
        Transpor os elementos, salvos como paths, em utilidades do jogo
        '''

        #---------------
        #Background

        try:
            self.background = pygame.transform.scale(pygame.image.load(self.background),(self.screen.width, self.screen.height))
        except:
            self.background = pygame.transform.scale(pygame.image.load('./Art/Backgrounds/default.jpg'),(self.screen.width, self.screen.height))

        #---------------
        #Título

        self.title = Image(
            parent_surface=self.screen, 
            image=self.title["Art"], 
            position=self.title["Position"], 
            size=self.title["Size"]
        )

        #---------------
        #Retorno

        if self.previous != 'No':
            self.previous = Button(
                parent_surface=self.screen, 
                title=self.previous['Path'],
                image='./Art/Buttons/Return.png', 
                position=self.previous['Position'], 
                size=self.previous['Size']
            )

        #---------------
        #Elements

        for block in self.elements_list.keys():
            div = Div(
                parent_surface=self.screen,
                title=block,
                position=self.elements_list[block]['Position'],
                size=self.elements_list[block]['Size']
            )
            for element, values in self.elements_list[block]['Elements'].items():
                if values['Type'] == "Button":
                    div.elements[element] = Button(
                        parent_surface=div,
                        title=element,
                        image=values['Art'],
                        position=values['Position'],
                        size=values['Size']
                        )
                elif values['Type'] == "Input":
                    div.elements[element] = Input(
                        parent_surface=div,
                        c_input=element,
                        options=values['Options'],
                        size=values['Size'],
                        position=values['Position']
                        )
                elif values['Type'] == "Column Name":
                    div.elements[element] = AreaText(
                        parent_surface=div,
                        color=colors['orange'],
                        border_color=colors['dark_orange'],
                        border_width=2,
                        size=values['Size'],
                        position=values['Position'],
                        text=values['Text'],
                        text_size=40,
                        text_color=colors['black']
                    )

            div.check_elements_end()
            self.elements[block] = div

                

    def update(self):

        self.screen.surf.blit(self.background, (0,0))
        self.title.update()
        if self.previous != 'No':
            self.previous.update()
        for name, block in self.elements.items():
            block.update()

    def click(self, x, y):

        if self.previous.mouse_colidiu(x,y):
            self.sm.trocar_tela(self.previous.title)
        for div_name, div in self.elements.items():
            for title, element in self.elements[div_name].elements.items():
                #Os valores de x e y tem que ser proporcionais à posição dos elementos na surface (TESTE)
                if element.mouse_colidiu(x - div.rect.x,y - div.rect.y):
                    print('colidiu')
                    self.sm.trocar_tela(title)
                    

    def scroll_up(self,x,y):
        for div in self.elements.values():
            if div.mouse_colidiu(x,y):
                div.scroll_up()


    def scroll_down(self,x,y):
        for div in self.elements.values():
            if div.mouse_colidiu(x,y):
                div.scroll_down()