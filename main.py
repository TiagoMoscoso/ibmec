# Importar bibliotecas
from base_de_dados import BaseDeDados
from clientes.clientes import Clientes
from pedidos.pedidos import Pedidos
from servicos.servicos import Servicos


from clientes.opcoesclientes import OpcoesCliente
from servicos.opcoesservicos import OpcoesServicos
from pedidos.opcoespedidos import OpcoesPedidos

# Caminho do arquivo Excel
arquivo_excel = "./perez_grafica.xlsx"

bd = BaseDeDados("perez_grafica.xlsx")


clientes = Clientes(bd)
clientes.mostrar_clientes()

pedidos = Pedidos(bd)
pedidos.mostrar_pedidos()

servicos = Servicos(bd)
servicos.mostrar_servicos()

resp = 1

while resp > 0:
    print("1 - Clientes")
    print("2 - Serviços")
    print("3 - Pedidos")
    print("0 - Sair")

    resp = int(input("Qual aba você quer editar? "))


    if resp == 1:
        OpcoesCliente(clientes=clientes)

    if resp == 2:
        OpcoesServicos(servicos=servicos)

    if resp == 3:
        OpcoesPedidos(pedidos=pedidos)

        

