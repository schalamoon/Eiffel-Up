import pyxel

class Jogo:

    def __init__(self):

        #Define tela, título do jogo e fps
        pyxel.init(160, 120, title="Eiffel Up", fps = 50)

        #Imagem do balão
        pyxel.load("jogo.pyxres")

        #Define a velocidade do balão quando ele va verticalmente
        self.x = 80
        self.y = 100
        self.velocidade = 1

        pyxel.run(self.update, self.draw)


    def update(self):
        #Q para fechar o jogo
        if pyxel.btnp(pyxel.KEY_Q):
            pyxel.quit()

        if self.y > 0:
            self.y = self.y - self.velocidade

        else:
            self.y = 0

        #movimenta balão para esquerda
        if pyxel.btn(pyxel.KEY_LEFT):
            self.x = self.x - 1

        #movimenta balão para direita 
        if pyxel.btn(pyxel.KEY_RIGHT):
            self.x = self.x + 1

        if self.x < 0:
            self.x = 0

        if self.x > 128:
            self.x = 128

    def draw(self):
        pyxel.cls(0)
        #Desenha o balão
        pyxel.blt(self.x, self.y, 0, 0, 0, 16, 16, 0, scale=2.0)


Jogo()