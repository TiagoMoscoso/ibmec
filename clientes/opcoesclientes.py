from clientes.clientes import Clientes

class OpcoesCliente:
    def __init__(self, clientes: Clientes):
        self.clientes = clientes
        self.opcoes()

    def opcoes(self):
        while True:
            print("\n=== MENU CLIENTES ===")
            self.clientes.mostrar_clientes()
            print("-----------------------")
            print("1 - Adicionar Cliente")
            print("2 - Remover Cliente")
            print("3 - Editar Cliente")
            print("4 - Procurar Cliente")
            print("0 - Voltar")
            print("-----------------------")

            
            resp = int(input("Qual operação deseja realizar? "))


            if resp == 1:
                self.adicionar()
            elif resp == 2:
                self.remover()
            elif resp == 3:
                self.editar()
            elif resp == 4:
                self.procurar()
            else:
                print("Voltando ao menu principal...")
                break


    def adicionar(self):
        print("\n=== Adicionar Novo Cliente ===")
        cpf = input("CPF/CNPJ: ").strip()
        nome = input("Nome: ").strip()
        email = input("E-mail: ").strip()
        telefone = input("Telefone: ").strip()

        self.clientes.adicionar_cliente(cpf, nome, email, telefone)
        print(f"\nCliente '{nome}' adicionado com sucesso!")

    def remover(self):
        cpf = input("\nDigite o CPF/CNPJ do cliente que deseja remover: ").strip()
        self.clientes.remover_cliente(cpf)

    def editar(self):
        cpf = input("\nDigite o CPF/CNPJ do cliente que deseja editar: ").strip()
        self.clientes.editar_cliente(cpf)

    def procurar(self):
        termo = input("\nDigite parte do nome ou CPF/CNPJ: ").strip()
        self.clientes.procurar_cliente(termo)
