class Heroi:
    def __init__(self, nome, idade, tipo):
        self.nome = nome
        self.idade = idade
        self.tipo = tipo
    
    def atacar(self):
        if self.tipo == "mago":
            ataque = "magia"
        elif self.tipo == "guerreiro":
            ataque = "espada"
        elif self.tipo == "monge":
            ataque = "artes marciais"
        elif self.tipo == "ninja":
            ataque = "shuriken"
        else:
            ataque = "os punhos"
        print (f"o {self.tipo} atacou usando {ataque}")

# Entrada de dados do heroi
nome = input("Digite o nome do seu herói: ")
idade = int(input("Digite a idade do seu herói: "))
tipo = input("Digite o tipo do seu herói: ")

#Criando o herói
heroi = Heroi(nome, idade, tipo)

#Saída
heroi.atacar()
