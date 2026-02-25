class Veiculo2:
    def movimenta(self):
        print(f'Sou um veiculo e me desloco')
    
    def __init__(self, fabrica, model):
        self.__fabrica = fabrica  # ATRIBUTOS PRIVADO
        self.__model = model# ATRIBUTOS PRIVADO
        self.__regis = None# ATRIBUTOS PRIVADO
# setter
    def set_num_registro(self, registro):
        self.__regis = registro
# getter
    def get_fab_modelo(self):
     print(f'modelo: {self.__model}, fabricante: {self.__fabrica}.\n ')

    def get_num_registro(self):
         return self.__regis

class Carro(Veiculo):
    def movimentar(self):
        print(f'Sou um carro e ando pelas ruas')


if __name__=='__main__':
    meu_veiculo2 = Veiculo2('GM','CADILLAC ESCALADE')
    meu_veiculo2.movimenta()
    meu_veiculo2.get_fab_modelo()
    meu_veiculo2.set_num_registro(34344)
    print(f'registro :{meu_veiculo2.get_num_registro()}')

    meu_carro = Carro('Volkswagem','Polo')
    meu_carro.movimentar()