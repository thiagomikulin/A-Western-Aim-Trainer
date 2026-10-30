from source.dependencies.config import pygame, fps, colors, time, randint
from source.game.enemy import Enemy
from source.interface import text as m_text, image

class Game():
    def __init__(self, screen_manager, background, positions: list):
        self.screen_manager = screen_manager
        self.window = self.screen_manager.screen
        self.background = pygame.transform.scale(pygame.image.load(background), (self.window.width, self.window.height))
        self.positions = positions
        self.enemies = []
        self.covers = []
        self.paused = False
        self.load_level()
        self.ammo = 6
        self.total_ammo = 6
        self.reload_time = fps #1 Seg para recarregar
        self.current_reload = 0
        self.reloading = False
        self.points = 0
        self.start_time = time.time()
        self.cur_time = time.time()
        self.time = round(self.cur_time - self.start_time, 2)
        self.goal = 10
        self.label_points = m_text.Text(self.window, f'Points: {self.points}/{self.goal}', 20, colors['black'], (10,10))
        self.label_ammo = m_text.Text(self.window, f'Ammo: {self.ammo}/{self.total_ammo}', 20, colors['black'], (10,30))
        self.label_time = m_text.Text(self.window, f'Time: {self.time}', 20, colors['black'], (self.window.width - 150, 10))
        self.label_reload = m_text.Text(self.window, 'Reload!!!', 20, colors['black'], (self.window.width // 2,self.window.height // 2))
        self.label_reloading = m_text.Text(self.window, 'Reloading...', 20, colors['black'], (self.window.width // 2,self.window.height // 2))
        self.time = 0

    def load_level(self):

        #Carregar inimigos nas posições
        for position in self.positions:
            self.enemies.append(Enemy(self.window, "./Art/Enemies/test.jpeg", position, (0.1, 0.1)))
            self.covers.append(image.Image(self.window, './Art/Backgrounds/test.png', position, (0.1, 0.1)))

    def start(self):
        self.start_time = time.time()
        self.cur_time = time.time()
        self.time = round(self.cur_time -self.start_time, 2)
        self.points = 0
        self.ammo = self.total_ammo
        self.reposition_enemy()

    def update(self):
        self.window.surf.blit(self.background, (0,0))
        if not self.paused:
            #Carregar inimigos da lista de inimigos
            for enemy in self.enemies:
                enemy.update()
            #Carregar barreiras na frente
            for barreira in self.covers:
                barreira.update()
            self.cur_time = time.time()
            self.time = round(self.cur_time - self.start_time, 2)
            self.label_points.update(f'Points: {self.points}/{self.goal}')
            self.label_ammo.update(f'Ammo: {self.ammo}/{self.total_ammo}')
            self.label_time.update(f'Time: {self.time}')
            #Alerta de munição
            self.check_ammo()

            self.reload()

            self.check_end()
        else:
            pass
            #Carregar menu de pausa
        
    def shoot(self, x, y):

        if self.ammo == 0:
            pass #Impedir o tiro
        else:
            self.ammo -= 1
            #Impede o jogador de "ganhar ponto" ao acertar um cover de inimigo
            for cover in self.covers:
                if cover.mouse_colidiu(x,y):
                    self.points -= 1
            for enemy in self.enemies:
                if enemy.mouse_colidiu(x,y):
                    self.points += 1
            self.reposition_enemy()

    def check_ammo(self):
        if self.ammo == 0:
            if self.reloading == False:
                self.label_reload.update()
            else:
                self.label_reloading.update()

    def reload(self):
        if self.reloading:
            self.current_reload += 1
            if self.current_reload >= self.reload_time:
                self.ammo = 6
                self.reloading = False
                self.current_reload = 0

    def reload_weapon(self):
        self.reloading = True

    def check_end(self):
        if self.points >= self.goal:
            self.screen_manager.score(self.points, self.time, self.screen_manager.current)
            self.screen_manager.trocar_tela('Score')

    def pause(self):
        if self.paused:
            self.paused = False
        else:
            self.paused = True

    def reposition_enemy(self):
        enemy_to_shoot = randint(0, len(self.enemies) - 1)
        for enemy in self.enemies:
            enemy.disable_shootable()
        print(enemy_to_shoot)
        self.enemies[enemy_to_shoot].enable_shootable()




