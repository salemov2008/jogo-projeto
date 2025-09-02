import pygame
import random

# 1. Configurações Iniciais do Pygame
pygame.init()

# 2. Configurações da Tela
LARGURA_TELA = 800
ALTURA_TELA = 600
tela = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA))
pygame.display.set_caption("Space Shooter - Demo")

# Cores
PRETO = (0, 0, 0)
BRANCO = (255, 255, 255)
VERMELHO = (255, 0, 0)
AZUL = (0, 0, 255)


# 3. Classes do Jogo (usando retângulos)
class Nave(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((50, 50))
        self.image.fill(AZUL)
        self.rect = self.image.get_rect()
        self.rect.centerx = LARGURA_TELA // 2
        self.rect.bottom = ALTURA_TELA - 10
        self.velocidade_x = 0

    def update(self):
        self.rect.x += self.velocidade_x
        # Limita o movimento dentro da tela
        if self.rect.right > LARGURA_TELA:
            self.rect.right = LARGURA_TELA
        if self.rect.left < 0:
            self.rect.left = 0

    def atirar(self):
        tiro = Tiro(self.rect.centerx, self.rect.top)
        todos_os_sprites.add(tiro)
        tiros.add(tiro)


class Asteroide(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((40, 40))
        self.image.fill(VERMELHO)
        self.rect = self.image.get_rect()
        self.rect.x = random.randrange(LARGURA_TELA - self.rect.width)
        self.rect.y = random.randrange(-100, -40)
        self.velocidade_y = random.randrange(1, 8)
        self.velocidade_x = random.randrange(-3, 3)

    def update(self):
        self.rect.y += self.velocidade_y
        self.rect.x += self.velocidade_x
        # Se o asteroide sair da tela, ele ressurge no topo
        if self.rect.top > ALTURA_TELA + 10 or self.rect.left < -25 or self.rect.right > LARGURA_TELA + 25:
            self.rect.x = random.randrange(LARGURA_TELA - self.rect.width)
            self.rect.y = random.randrange(-100, -40)
            self.velocidade_y = random.randrange(1, 8)


class Tiro(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((10, 20))
        self.image.fill(BRANCO)
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.bottom = y
        self.velocidade_y = -10

    def update(self):
        self.rect.y += self.velocidade_y
        # Remove o tiro se ele sair da tela
        if self.rect.bottom < 0:
            self.kill()


# 4. Grupos de Sprites
todos_os_sprites = pygame.sprite.Group()
asteroides = pygame.sprite.Group()
tiros = pygame.sprite.Group()

nave_jogador = Nave()
todos_os_sprites.add(nave_jogador)

for i in range(10):  # Cria 10 asteroides
    asteroide = Asteroide()
    todos_os_sprites.add(asteroide)
    asteroides.add(asteroide)

# 5. Loop Principal do Jogo
relogio = pygame.time.Clock()
pontuacao = 0
fonte = pygame.font.Font(None, 36)

rodando = True
while rodando:
    # 6. Taxa de Quadros por Segundo (FPS)
    relogio.tick(60)

    # 7. Processamento de Eventos (Entrada do Jogador)
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
        elif evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_LEFT or evento.key == pygame.K_a:
                nave_jogador.velocidade_x = -5
            elif evento.key == pygame.K_RIGHT or evento.key == pygame.K_d:
                nave_jogador.velocidade_x = 5
            elif evento.key == pygame.K_SPACE:
                nave_jogador.atirar()
        elif evento.type == pygame.KEYUP:
            if evento.key == pygame.K_LEFT or evento.key == pygame.K_RIGHT or evento.key == pygame.K_a or evento.key == pygame.K_d:
                nave_jogador.velocidade_x = 0

    # 8. Atualização dos Sprites
    todos_os_sprites.update()

    # 9. Verificação de Colisões
    # Colisão entre tiro e asteroide
    colisoes = pygame.sprite.groupcollide(asteroides, tiros, True, True)
    for colisao in colisoes:
        pontuacao += 10
        # Cria um novo asteroide no lugar do que foi destruído
        asteroide_novo = Asteroide()
        todos_os_sprites.add(asteroide_novo)
        asteroides.add(asteroide_novo)

    # Colisão entre nave e asteroide
    colisoes_nave = pygame.sprite.spritecollide(nave_jogador, asteroides, False)
    if colisoes_nave:
        rodando = False  # Fim do jogo

    # 10. Desenho na Tela
    tela.fill(PRETO)
    todos_os_sprites.draw(tela)

    # 11. Exibição da Pontuação
    texto_pontuacao = fonte.render(f"Pontuação: {pontuacao}", True, BRANCO)
    tela.blit(texto_pontuacao, (10, 10))

    # 12. Atualiza a Tela
    pygame.display.flip()

# 13. Fim do Jogo
print(f"Fim de Jogo! Sua pontuação foi: {pontuacao}")
pygame.quit()