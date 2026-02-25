# Programacao Orientada a Objetos
# CLasses e Objetos

class Veiculo:
    def movimentar(self):
        print(f'Sou um veiculo e me desloco')
    
    def __init__(self, fabricante, modelo):
        self.fabricante = fabricante  # ATRIBUTOS PUBLICOS
        self.modelo = modelo# ATRIBUTOS PUBLICOS
        self.registro = None# ATRIBUTOS PUBLICOS

if __name__=='__main__':
    meu_veiculo = Veiculo('GM','CADILLAC ESCALADE')
    meu_veiculo.movimentar()
    print(meu_veiculo.fabricante)
    print(meu_veiculo.modelo)

# ---- GETTER------acessar atributos encapsulada

class Veiculo:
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

class Motocicleta(Veiculo):
    def movimentar(self):
        print(f'Sou muito rapida')

class Aviao(Veiculo):
    def __init__(self, fabrica, model,categoria):
        self.__cat = categoria
        super().__init__(fabrica,model)

    def get_categoria(self):
        return self.get_categoria
    
    def movimenta(self):
        print(f'Adoro voar')
        



if __name__=='__main__':
    meu_veiculo2 = Veiculo('GM','CADILLAC ESCALADE')
    meu_veiculo2.movimenta()
    meu_veiculo2.get_fab_modelo()
    meu_veiculo2.set_num_registro(34344)
    print(f'registro :{meu_veiculo2.get_num_registro()}')

    meu_carro = Carro('Volkswagem','Polo')
    meu_carro.movimentar()
    meu_carro.get_fab_modelo()

    moto = Motocicleta('HONDA','African Twin')
    moto.movimentar()
    moto.get_fab_modelo()

    meu_aviao = Aviao('Boeing','747','Comercial')
    meu_aviao.movimenta()
    meu_aviao.get_fab_modelo()
    meu_aviao.get_categoria()
    

 
        
        
