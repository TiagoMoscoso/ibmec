import pandas as pd

class BaseDeDados:
    
    
    def __init__(self, caminho_do_xlslx):

        self.__clientes = pd.read_excel(caminho_do_xlslx, sheet_name="Clientes")

        self.__servicos = pd.read_excel(caminho_do_xlslx, sheet_name="Serviços")

        self.__pedidos = pd.read_excel(caminho_do_xlslx, sheet_name="Pedidos")
        
        
        pass
    
    def PegaClientes(self):
        return self.__clientes

    def PegaServicos(self):
        return self.__servicos

    def PegaPedidos(self):
        return self.__pedidos
    
    