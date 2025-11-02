from base_de_dados import BaseDeDados
from tabulate import tabulate

class Clientes:
    def __init__(self, base_de_dados: BaseDeDados):
        self.clientes_dict = {}

        for _, linha in base_de_dados.PegaClientes().iterrows():
            cpf = str(linha["CPF/CNPJ"])
            self.clientes_dict[cpf] = {
                "Nome": linha["Nome"],
                "E-mail": linha["E-mail"],
                "Telefone": linha["Telefone"]
            }

    def mostrar_clientes(self):
        if not self.clientes_dict:
            print("Nenhum cliente encontrado.")
            return

        tabela = []
        for cpf, dados in self.clientes_dict.items():
            tabela.append([cpf, dados["Nome"], dados["E-mail"], dados["Telefone"]])

        print(tabulate(
            tabela,
            headers=["CPF/CNPJ", "Nome", "E-mail", "Telefone"],
            tablefmt="fancy_grid"
        ))

    def adicionar_cliente(self, cpf, nome, email, telefone):
        if cpf in self.clientes_dict:
            print("Já existe um cliente com esse CPF/CNPJ.")
            return
        self.clientes_dict[cpf] = {
            "Nome": nome,
            "E-mail": email,
            "Telefone": telefone
        }

    def remover_cliente(self, cpf):
        if cpf in self.clientes_dict:
            removido = self.clientes_dict.pop(cpf)
            print(f"Cliente '{removido['Nome']}' removido com sucesso.")
        else:
            print("Cliente não encontrado.")

    def editar_cliente(self, cpf):
        if cpf not in self.clientes_dict:
            print("Cliente não encontrado.")
            return

        print(f"\nEditando cliente {self.clientes_dict[cpf]['Nome']}:")
        nome = input("Novo nome (deixe em branco para manter): ").strip()
        email = input("Novo e-mail (deixe em branco para manter): ").strip()
        telefone = input("Novo telefone (deixe em branco para manter): ").strip()

        if nome:
            self.clientes_dict[cpf]["Nome"] = nome
        if email:
            self.clientes_dict[cpf]["E-mail"] = email
        if telefone:
            self.clientes_dict[cpf]["Telefone"] = telefone

        print("Cliente atualizado com sucesso!")

    def procurar_cliente(self, termo):
        encontrados = {
            cpf: dados for cpf, dados in self.clientes_dict.items()
            if termo.lower() in cpf.lower() or termo.lower() in dados["Nome"].lower()
        }

        if not encontrados:
            print("Nenhum cliente encontrado com esse termo.")
            return

        tabela = []
        for cpf, dados in encontrados.items():
            tabela.append([cpf, dados["Nome"], dados["E-mail"], dados["Telefone"]])

        print(tabulate(
            tabela,
            headers=["CPF/CNPJ", "Nome", "E-mail", "Telefone"],
            tablefmt="fancy_grid"
        ))
