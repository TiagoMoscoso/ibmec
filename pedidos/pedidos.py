from tabulate import tabulate
from base_de_dados import BaseDeDados

class Pedidos:
    def __init__(self, base_de_dados: BaseDeDados):
        self.__pedidos_dict = {}

        for _, linha in base_de_dados.PegaPedidos().iterrows():
            id_pedido = int(linha["ID"])
            self.__pedidos_dict[id_pedido] = {
                "Nome do Cliente": linha["Nome do Cliente"],
                "CPF/CNPJ": linha["CPF/CNPJ"],
                "Serviço": linha["Serviço"],
                "Data do Pedido": linha["Data do Pedido"],
                "Data de Entrega": linha["Data de Entrega"],
                "Valor do Pedido (R$)": linha["Valor do Pedido (R$)"],
                "Status do Pedido": linha["Status do Pedido"]
            }


    def __proximo_id(self) -> int:
        return (max(self.__pedidos_dict.keys()) + 1) if self.__pedidos_dict else 1

    def mostrar_pedidos(self, somente=None, termo=None):
        if not self.__pedidos_dict:
            print("Nenhum pedido encontrado.")
            return

        def passa_filtro(d):
            if somente and str(d["Status do Pedido"]).lower() != str(somente).lower():
                return False
            if termo:
                t = str(termo).lower()
                return any(t in str(v).lower() for k, v in d.items()
                           if k in ("Nome do Cliente", "CPF/CNPJ", "Serviço", "Status do Pedido"))
            return True

        tabela = []
        for id_pedido, dados in self.__pedidos_dict.items():
            if not passa_filtro(dados):
                continue
            tabela.append([
                id_pedido,
                dados["Nome do Cliente"],
                dados["CPF/CNPJ"],
                dados["Serviço"],
                dados["Data do Pedido"],
                dados["Data de Entrega"],
                dados["Valor do Pedido (R$)"],
                dados["Status do Pedido"]
            ])

        if not tabela:
            print("Nenhum pedido corresponde aos filtros.")
            return

        print(tabulate(
            tabela,
            headers=["ID", "Nome do Cliente", "CPF/CNPJ", "Serviço",
                     "Data do Pedido", "Data de Entrega", "Valor (R$)", "Status"],
            tablefmt="fancy_grid"
        ))

    def adicionar_pedido(self, nome_cliente, cpf, servico,
                         data_pedido, data_entrega, valor, status):
        try:
            valor_float = float(str(valor).replace(",", "."))
        except ValueError:
            print("Valor inválido. Use número (ex.: 199.90).")
            return

        novo_id = self.__proximo_id()
        self.__pedidos_dict[novo_id] = {
            "Nome do Cliente": nome_cliente,
            "CPF/CNPJ": cpf,
            "Serviço": servico,
            "Data do Pedido": data_pedido,
            "Data de Entrega": data_entrega,
            "Valor do Pedido (R$)": valor_float,
            "Status do Pedido": status
        }
        print(f"Pedido {novo_id} adicionado com sucesso.")

    def remover_pedido(self, id_pedido: int):
        if id_pedido in self.__pedidos_dict:
            self.__pedidos_dict.pop(id_pedido)
            print(f"Pedido {id_pedido} removido com sucesso.")
        else:
            print("Pedido não encontrado.")

    def editar_pedido(self, id_pedido: int):
        if id_pedido not in self.__pedidos_dict:
            print("Pedido não encontrado.")
            return

        atual = self.__pedidos_dict[id_pedido]
        print(f"\nEditando pedido {id_pedido} ({atual['Nome do Cliente']}):")
        nome = input("Novo Nome do Cliente (enter para manter): ").strip()
        cpf = input("Novo CPF/CNPJ (enter para manter): ").strip()
        servico = input("Novo Serviço (enter para manter): ").strip()
        data_pedido = input("Nova Data do Pedido (enter para manter): ").strip()
        data_entrega = input("Nova Data de Entrega (enter para manter): ").strip()
        valor = input("Novo Valor (R$) (enter para manter): ").strip()
        status = input("Novo Status do Pedido (enter para manter): ").strip()

        if nome: atual["Nome do Cliente"] = nome
        if cpf: atual["CPF/CNPJ"] = cpf
        if servico: atual["Serviço"] = servico
        if data_pedido: atual["Data do Pedido"] = data_pedido
        if data_entrega: atual["Data de Entrega"] = data_entrega
        if valor:
            try:
                atual["Valor do Pedido (R$)"] = float(valor.replace(",", "."))
            except ValueError:
                print("Valor inválido; mantendo o anterior.")
        if status: atual["Status do Pedido"] = status

        print("Pedido atualizado com sucesso!")

    def procurar_pedido(self, termo: str):
        self.mostrar_pedidos(termo=termo)
