class Pessoa():

    def __init__(self, nome, idade, altura, sexo):
        self.nome = nome
        self.idade = idade
        self.altura = altura
        self.sexo = sexo

    @property
    def nome(self):
            return self._nome
    @nome.setter
    def nome(self, valor):
         self._nome = valor

    @property
    def idade(self):
            return self._idade
    @idade.setter
    def idade(self, valor):
         self._idade = valor

    @property
    def altura(self):
            return self._altura
    @altura.setter
    def altura(self, valor):
         self._altura = valor

    @property
    def sexo(self):
            return self._sexo
    @altura.setter
    def sexo(self, valor):
         self._sexo = valor


    def falar(self):
        return print(f'Oi! meu nome é {self.nome}')
    
    def contar(self):
        return print(f'minha idade é {self.idade}')
    
    def medir(self):
        return print(f'minha altura é {self.altura}')
    
    def genero(self):
        return print(f'eu sou do sexo {self.sexo}')
    
pessoa1 = Pessoa('Vitória', 17, 1.57, 'Feminino')
pessoa1.falar()
pessoa1.contar()
pessoa1.medir()
pessoa1.genero()

