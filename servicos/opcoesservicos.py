from servicos.servicos import Servicos

class OpcoesServicos:
    def __init__(self, servicos: Servicos):
        self.servicos = servicos
        self.opcoes()

    def opcoes(self):
        while True:
            print("\n=== MENU SERVIÇOS ===")
            self.servicos.mostrar_servicos()
            print("-----------------------")
            print("1 - Adicionar Serviço")
            print("2 - Remover Serviço")
            print("3 - Editar Serviço")
            print("4 - Procurar Serviço")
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
            elif resp == 0:
                print("Voltando ao menu principal...")
                break
            else:
                print("Opção inválida.")

    def adicionar(self):
        print("\n=== Adicionar Novo Serviço ===")
        nome = input("Nome: ").strip()
        descricao = input("Descrição: ").strip()
        self.servicos.adicionar_servico(nome, descricao)

    def remover(self):
        try:
            ids = int(input("\nID do serviço para remover: ").strip())
        except ValueError:
            print("ID inválido.")
            return
        self.servicos.remover_servico(ids)

    def editar(self):
        try:
            ids = int(input("\nID do serviço para editar: ").strip())
        except ValueError:
            print("ID inválido.")
            return
        self.servicos.editar_servico(ids)

    def procurar(self):
        termo = input("\nBuscar por termo (nome/descrição): ").strip()
        self.servicos.procurar_servico(termo)
