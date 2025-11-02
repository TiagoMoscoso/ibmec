from textwrap import fill
from tabulate import tabulate
from base_de_dados import BaseDeDados

class Servicos:
    def __init__(self, base_de_dados: BaseDeDados):
        self.__servicos_dict = {}

        for _, linha in base_de_dados.PegaServicos().iterrows():
            id_servico = int(linha["ID"])
            self.__servicos_dict[id_servico] = {
                "Nome": linha["Nome"],
                "Descricao": linha["Descrição"]
            }

    def __proximo_id(self) -> int:
        return (max(self.__servicos_dict.keys()) + 1) if self.__servicos_dict else 1

    def mostrar_servicos(self, termo: str | None = None):
        if not self.__servicos_dict:
            print("Nenhum serviço encontrado.")
            return

        def passa_filtro(d):
            if not termo:
                return True
            t = str(termo).lower()
            return (t in str(d["Nome"]).lower()) or (t in str(d["Descricao"]).lower())

        tabela = []
        for id_servico, dados in self.__servicos_dict.items():
            if not passa_filtro(dados):
                continue
            descricao_formatada = fill(dados["Descricao"], width=80)
            tabela.append([id_servico, dados["Nome"], descricao_formatada])

        if not tabela:
            print("Nenhum serviço corresponde ao filtro.")
            return

        print(tabulate(
            tabela,
            headers=["ID", "Nome", "Descrição"],
            tablefmt="fancy_grid"
        ))

    def adicionar_servico(self, nome: str, descricao: str):
        novo_id = self.__proximo_id()
        self.__servicos_dict[novo_id] = {"Nome": nome, "Descricao": descricao}
        print(f"Serviço {novo_id} adicionado com sucesso.")

    def remover_servico(self, id_servico: int):
        if id_servico in self.__servicos_dict:
            removido = self.__servicos_dict.pop(id_servico)
            print(f"Serviço '{removido['Nome']}' removido com sucesso.")
        else:
            print("Serviço não encontrado.")

    def editar_servico(self, id_servico: int):
        if id_servico not in self.__servicos_dict:
            print("Serviço não encontrado.")
            return

        atual = self.__servicos_dict[id_servico]
        print(f"\nEditando serviço {id_servico} ({atual['Nome']}):")
        nome = input("Novo Nome (enter para manter): ").strip()
        descricao = input("Nova Descrição (enter para manter): ").strip()

        if nome:
            atual["Nome"] = nome
        if descricao:
            atual["Descricao"] = descricao

        print("Serviço atualizado com sucesso!")

    def procurar_servico(self, termo: str):
        self.mostrar_servicos(termo=termo)
