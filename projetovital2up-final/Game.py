import pygame as pg
import random
import math

class Ranking:
    def __init__(self, file_path="ranking.txt"):
        self.file_path = file_path
        self.scores = self.load_scores()

    def load_scores(self):
        data = []
        try:
            with open(self.file_path, "r") as f:
                for line in f.readlines():
                    name, score = line.strip().split("|")
                    data.append([name, int(score)])
        except:
            pass
        return data

    def add_score(self, name, score):
        self.scores.append([name, score])
        self.scores = sorted(self.scores, key=lambda x: x[1], reverse=True)[:10]
        self.save_scores()

    def save_scores(self):
        with open(self.file_path, "w") as f:
            for name, score in self.scores:
                f.write(f"{name}|{score}\n")

    def draw(self, window, font):
        title = font.render("TOP 10 RANKING", True, (255,255,255))
        window.blit(title, (1100, 300))

        y = 340
        for i, (name, score) in enumerate(self.scores):
            entry = font.render(f"{i+1}. {name} - {score}", True, (255,255,255))
            window.blit(entry, (1100, y))
            y += 30


class Player:
    def __init__(self):
        self.name = ""
        self.score = 0


class TypingShooter:
    def __init__(self):
        self.white = (255,255,255)
        self.black = (0,0,0)
        self.green = (0,255,0)
        self.red   = (255,0,0)

        self.window = pg.display.set_mode((1500, 900))

        pg.font.init()
        self.font = pg.font.SysFont("Courier New", 25, bold=True)

        self.clock = pg.time.Clock()

        background = pg.image.load('./background.jpg')
        spaceship  = pg.image.load('./spaceship.png')
        enemy_lv_1 = pg.image.load('./enemy_lv_1.png')
        enemy_lv_3 = pg.image.load('./enemy_lv_3.png')
        enemy_lv_5 = pg.image.load('./enemy_lv_5.png')
        self.background = pg.transform.scale(background, (1500, 900))
        self.spaceship  = pg.transform.scale(spaceship, (92,110))
        self.enemy_lv_1 = pg.transform.scale(enemy_lv_1, (65,65))
        self.enemy_lv_3 = pg.transform.scale(enemy_lv_3, (80,72))
        self.enemy_lv_5 = pg.transform.scale(enemy_lv_5, (90,90))

        # palavras
        self.words_5 = [
            'canto', 'prato', 'vento', 'certo', 'livro', 'plano', 'festa', 'carta', 'firme', 'campo',
            'verde', 'areia', 'primo', 'banco', 'cobre', 'ferro', 'folha', 'setor', 'claro', 'feira',
            'limpo', 'tarde', 'noite', 'andar', 'porto', 'nuvem', 'risco', 'jovem', 'posto', 'teste',
            'custo', 'metas', 'dente', 'farol', 'ganho', 'gosto', 'curso', 'dados', 'etapa', 'forma',
            'fonte', 'lente', 'marca', 'pacto', 'pista', 'ponto', 'serie', 'sinal', 'chave', 'trama',
            'vazio', 'astro', 'barra', 'cinto', 'cobra', 'folga', 'grade', 'justo', 'lapis', 'mapas',
            'nobre', 'quase', 'regra', 'saldo', 'touro', 'unico', 'vindo', 'zebra', 'caixa', 'bolsa',
            'calmo', 'grupo', 'humor', 'ideia', 'julho', 'lenha', 'navio', 'pleno', 'barco', 'senha'
        ]
        self.words_7 = [
            'corrida', 'amizade', 'barulho', 'cultura', 'enxoval', 'jardins', 'leitura', 'naturez',
            'quebrar', 'retorno', 'sistema', 'teclado', 'visitar', 'zelador', 'caminho', 'desafio',
            'formado', 'garrafa', 'habitar', 'jornada', 'operado', 'palheta', 'querido', 'relatar',
            'salgado', 'tamanho', 'viagens', 'zangado', 'alicate', 'brincar', 'calçado', 'derrota',
            'elevado', 'fornada', 'honesto', 'julgado', 'lateral', 'meditar', 'unidade', 'consumo',
            'desenho', 'engajar', 'foguete', 'gramado', 'manobra', 'olharam', 'quartel', 'rabisco',
            'sorriso', 'tempero', 'urgente', 'carpete', 'enfeite', 'formosa', 'garante', 'interno'
        ]
        self.words_10 = ['computador', 'informaçao', 'relacionar', 'aproveitar', 'habilidade', 'pensamento', 'ferramenta',
            'capacidade', 'orientaçao', 'transporte', 'construçao', 'planejador', 'disciplina', 'argumentar',
            'fundamento', 'matematica', 'observador', 'questionar', 'realizando', 'universais', 'adaptativo',
            'habilitado', 'interativo', 'libertador', 'navegadora', 'objetivada', 'participar', 'qualificar',
            'utilizaçao', 'acelerador', 'biblioteca', 'carregador', 'dependente', 'facilidade', 'identidade',
            'justamente', 'manutençao', 'quantidade', 'reciclagem', 'utilizador', 'aprimorado', 'burocracia']
        
        self.words_15 = ['desenvolvimento', 'transformadores', 'desaparecimento', 'telecomunicaçao', 'reorganizadores',
            'identificadores', 'contraintuitivo', 'filosoficamente', 'teletransmissao', 'descarbonizaçao',
            'desconfiguraçao', 'interacionistas', 'socioeconomicas', 'espiritualidade', 'microcomputador',
            'desaconselhavel', 'fundamentalismo', 'obrigatoriedade', 'particularidade', 'paralelepipedos']

        self.typed_letters = 0
        self.typed_words   = 0
        self.score         = 0
        self.speed         = 1
        self.game_over     = False

        # estado inicial
        self.state = "name_input"     

        # Player
        self.player = Player()

        # Enemies
        self.reset_enemies()

        self.shots = []
        self.cannon = "left"

        self.ranking = Ranking()

    def reset_enemies(self):
        word_1 = random.choice(self.words_15)
        word_2 = random.choice(self.words_7)
        enemy_1_x = random.randint(600,1150)
        enemy_2_x = random.randint(50,450)
        enemy_1_y = random.randint(50,100)
        enemy_2_y = random.randint(50,100)

        self.enemies = [
            [5, word_1, "", [enemy_1_x, enemy_1_y], word_1, ""],
            [1, word_2, "", [enemy_2_x, enemy_2_y], word_2, ""]
        ]

    def clear_window(self):
        self.window.blit(self.background, (0,0))

    # ---------------------- TELA DE NOME -----------------------
    def draw_name_screen(self):
        pg.draw.rect(self.window, self.black, (450, 250, 600, 300))
        pg.draw.rect(self.window, self.white, (450, 250, 600, 300), 5)

        title = self.font.render("DIGITE SEU NOME:", True, self.white)
        self.window.blit(title, (750 - title.get_width()//2, 270))

        pg.draw.rect(self.window, self.white, (500, 350, 500, 50))
        txt = self.font.render(self.player.name, True, self.black)
        self.window.blit(txt, (510, 360))

        info = self.font.render("Pressione ENTER para começar", True, self.white)
        self.window.blit(info, (750 - info.get_width()//2, 430))

    # entrada do jogador no início
    def handle_name_input(self, key):
        if key == "\r":  # ENTER
            if len(self.player.name) > 0:
                self.state = "playing"
        elif key == "\b":  # BACKSPACE
            self.player.name = self.player.name[:-1]
        elif len(self.player.name) < 12 and key.isprintable():
            self.player.name += key

    
    def draw_spaceship_word(self, word, typed, pos):
        typed_surf = self.font.render(typed, True, self.green)
        untyped_surf = self.font.render(word, True, self.white)
        self.window.blit(typed_surf, (pos[0] + 100, pos[1] + 35))
        self.window.blit(untyped_surf, (pos[0] + 100 + typed_surf.get_width(), pos[1] + 35))

    def draw_spaceships(self):
        self.window.blit(self.spaceship, (705,750))
        for enemy in self.enemies:
            self.draw_spaceship_word(enemy[1], enemy[2], enemy[3])
            if enemy[0] == 1:
                self.window.blit(self.enemy_lv_1, enemy[3])
            elif enemy[0] == 3:
                self.window.blit(self.enemy_lv_3, enemy[3])
            else:
                self.window.blit(self.enemy_lv_5, enemy[3])

    def shots_animation(self):
        for i in range(len(self.shots)):
            delta_x = self.shots[i][2][0] - self.shots[i][1][0]
            delta_y = self.shots[i][2][1] - self.shots[i][1][1]
            angle = math.atan2(delta_y, delta_x)
            self.shots[i][1][0] += math.cos(angle)*15
            self.shots[i][1][1] += math.sin(angle)*15

            if self.shots[i][1][1] <= self.shots[i][2][1] and abs(self.shots[i][1][0] - self.shots[i][2][0]) <= 50:
                for ii in range(len(self.enemies)):
                    if self.shots[i][0] == self.enemies[ii][1][0:1]:
                        if self.shots[i][3][4] == self.enemies[ii][4]:
                            self.enemies[ii][2] += self.shots[i][0]
                            self.enemies[ii][1] = self.enemies[ii][1][1:]
                            self.shots.pop(i)
                            self.typed_letters += 1
                            return

    def enimies_animation(self):
        if not self.game_over:
            for enemy in self.enemies:
                enemy[3][1] += self.speed

    def keyboard(self, key):
        # tela inicial
        if self.state == "name_input":
            self.handle_name_input(key)
            return

        # digitando nome no fim do jogo
        if self.state == "game_over":
            if key == "\r":
                self.ranking.add_score(self.player.name, self.score)
                self.state = "restart_wait"
            return

        # jogando
        for enemy in self.enemies:
            if enemy[4][len(enemy[5]):len(enemy[5])+1] == key:
                enemy[5] += key
                if self.cannon == "left":
                    self.shots.append([key, [725,785], [enemy[3][0]+45, enemy[3][1]+80], enemy])
                    self.cannon = "right"
                else:
                    self.shots.append([key, [777,785], [enemy[3][0]+45, enemy[3][1]+80], enemy])
                    self.cannon = "left"

    def add_new_enemy(self):
        word_level = random.randint(1,4)
        x = random.randint(50,1150)

        if word_level == 1:
            w = random.choice(self.words_5)
            self.enemies.append([1,w,"",[x,-100],w,""])
        elif word_level == 2:
            w = random.choice(self.words_7)
            self.enemies.append([1,w,"",[x,-100],w,""])
        elif word_level == 3:
            w = random.choice(self.words_10)
            self.enemies.append([3,w,"",[x,-100],w,""])
        else:
            w = random.choice(self.words_15)
            self.enemies.append([5,w,"",[x,-100],w,""])

    def check_for_enemies(self):
        if len(self.enemies) == 0:
            self.add_new_enemy()
        elif self.enemies[-1][3][1] >= 50 and len(self.enemies) <= 5:
            self.add_new_enemy()

    def destroy_enemy(self):
        for i in range(len(self.enemies)):
            if len(self.enemies[i][1]) == 0:
                self.enemies.pop(i)
                self.typed_words += 1
                return

    def game_speed(self):
        self.speed = min(0.75 + ((self.score//100)/10), 2)

    def game_score(self):
        self.score = self.typed_letters + (self.typed_words*5)
        self.player.score = self.score  # salva internamente
        txt = self.font.render(f"Score: {self.score}", True, self.white)
        self.window.blit(txt, (0,875))

    def is_game_over(self):
        for enemy in self.enemies:
            limit = 900 - (65 if enemy[0]==1 else 72 if enemy[0]==3 else 90)
            if enemy[3][1] >= limit:
                self.state = "game_over"

    def game_over_screen(self):
        if self.state != "game_over":
            return

        pg.draw.rect(self.window, self.black, (450, 250, 600, 380))
        pg.draw.rect(self.window, self.white, (450, 250, 600, 380), 5)

        title = self.font.render("GAME OVER", True, self.white)
        self.window.blit(title, (750 - title.get_width()//2, 270))

        score_txt = self.font.render(f"Score: {self.score}", True, self.white)
        self.window.blit(score_txt, (750 - score_txt.get_width()//2, 310))

        info = self.font.render("Pressione ENTER para salvar o score", True, self.white)
        self.window.blit(info, (750 - info.get_width()//2, 360))

        self.ranking.draw(self.window, self.font)

    def restart(self, key):
        if self.state == "restart_wait" and key == "return":
            self.typed_letters = 0
            self.typed_words = 0
            self.score = 0
            self.speed = 0.5

            self.reset_enemies()
            self.shots = []
            self.cannon = "left"

            self.state = "name_input"
            self.player = Player()


typing_shooter = TypingShooter()


while True:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            quit()

        if event.type == pg.KEYDOWN:
            typing_shooter.keyboard(event.unicode)
            typing_shooter.restart(pg.key.name(event.key))

            if pg.key.name(event.key) == "escape":
                pg.quit()
                quit()

    typing_shooter.clock.tick(60)
    typing_shooter.clear_window()

    if typing_shooter.state == "name_input":
        typing_shooter.draw_name_screen()

    elif typing_shooter.state == "playing":
        typing_shooter.check_for_enemies()
        typing_shooter.draw_spaceships()
        typing_shooter.shots_animation()
        typing_shooter.enimies_animation()
        typing_shooter.game_score()
        typing_shooter.game_speed()
        typing_shooter.destroy_enemy()
        typing_shooter.is_game_over()

    else: 
        typing_shooter.game_over_screen()

    pg.display.update()
