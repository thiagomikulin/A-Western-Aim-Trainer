
from source.dependencies.config import pygame, colors
from source.interface.scoreline import ScoreLine

class Div(pygame.Surface):
    def __init__(self, parent_surface, title, position:tuple[float,float], size:tuple[float,float]):
        self.parent_surface = parent_surface
        self.title = title
        self.position = (self.parent_surface.width * position[0], self.parent_surface.height * position[1])
        self.size = (self.parent_surface.width * size[0], self.parent_surface.height * size[1])
        if self.title == 'Properties':
            super().__init__(self.size)
            self.fill(colors['red'])
        else:
            super().__init__(self.size, pygame.SRCALPHA)
            self.fill((255,0,0,1))
        self.rect = self.get_rect()
        self.rect.x = self.position[0]
        self.rect.y = self.position[1]
        self.elements = {}
        self.scroll_start=0
        self.scroll_end=0
        

    def check_elements_end(self):
        for value in self.elements.values():
            if str(value) == 'Button':
                self.scroll_end += value.height
            else:
                self.scroll_end += value.size[1]


    def add_elements(self, new_element:dict):
        if self.title == 'Scores':
            self.elements[new_element['id']]=ScoreLine(
                parent_surface=self,
                scores=new_element,
                position=(
                    self.elements_list['scoreline']['Position'][0] + self.elements_list['scoreline']['Increase'][0],
                    self.elements_list['scoreline']['Position'][1] + self.elements_list['scoreline']['Increase'][1]
                    )
            )



    def __str__(self):
        return self.title

    def update(self):
        self.parent_surface.surf.blit(self, (self.rect.x, self.rect.y))
        #print('div', self.position)
        for element in self.elements.values():
            element.update()

    #Subir placar de score - diminuir rect.y de todos os elementos na div, até chegar no topo (self.cur_position = 0)
    def scroll_up(self):
        print('scroll up')
        pass
        #for element in self.elements.values():
            #if 

    #Descer placar de score - aumentar rect.y de todos os elementos na div, até chegar no último elemento (self.cur_position = size[1] * len(score))
    def scroll_down(self):
        print('scroll down')
        pass
        #for element in self.elements.values():
            #if 

    def mouse_colidiu(self,x,y):
        return self.rect.collidepoint(x,y)
