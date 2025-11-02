from pedidos.pedidos import Pedidos

class OpcoesPedidos:
    def __init__(self, pedidos: Pedidos):
        self.pedidos = pedidos
        self.opcoes()

    def opcoes(self):
        while True:
            print("\n=== MENU PEDIDOS ===")
            self.pedidos.mostrar_pedidos()
            print("-----------------------")
            print("1 - Adicionar Pedido")
            print("2 - Remover Pedido")
            print("3 - Editar Pedido")
            print("4 - Procurar Pedido")
            print("5 - Filtrar por Status")
            print("0 - Voltar")
            print("-----------------------")

            try:
                resp = int(input("Qual operação deseja realizar? "))
            except ValueError:
                print("Digite um número válido!")
                continue

            if resp == 1:
                self.adicionar()
            elif resp == 2:
                self.remover()
            elif resp == 3:
                self.editar()
            elif resp == 4:
                self.procurar()
            elif resp == 5:
                self.filtrar_status()
            else:
                print("Voltando ao menu principal...")
                break

    def adicionar(self):
        print("\n=== Adicionar Novo Pedido ===")
        nome = input("Nome do Cliente: ").strip()
        cpf = input("CPF/CNPJ: ").strip()
        servico = input("Serviço: ").strip()
        data_pedido = input("Data do Pedido (ex.: 2025-11-02): ").strip()
        data_entrega = input("Data de Entrega (ex.: 2025-11-10): ").strip()
        valor = input("Valor do Pedido (R$): ").strip()
        status = input("Status do Pedido (ex.: Em Andamento, Concluído): ").strip()

        self.pedidos.adicionar_pedido(nome, cpf, servico, data_pedido, data_entrega, valor, status)

    def remover(self):
        try:
            idp = int(input("\nID do pedido para remover: ").strip())
        except ValueError:
            print("ID inválido.")
            return
        self.pedidos.remover_pedido(idp)

    def editar(self):
        try:
            idp = int(input("\nID do pedido para editar: ").strip())
        except ValueError:
            print("ID inválido.")
            return
        self.pedidos.editar_pedido(idp)

    def procurar(self):
        termo = input("\nBuscar por termo (nome/CPF/serviço/status): ").strip()
        self.pedidos.procurar_pedido(termo)

    def filtrar_status(self):
        status = input("\nMostrar somente status: ").strip()
        self.pedidos.mostrar_pedidos(somente=status)
