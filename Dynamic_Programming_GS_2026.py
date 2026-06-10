# Global Solution - Computational Thinking using AI / Dynamic Programming
# Integrantes:
# - Caio Berardo de Araújo, RM: 560357
# - Giovanni Romano Provazi, RM: 560434
# - Guilherme Augusto Caseiro, RM: 559765
# - Leonardo Fernandes Mesquita, RM: 559623
# - Vitor de Lima Domingues, RM: 561008

"""
Módulo de Otimização de Roteamento Espacial

Implementa uma estrutura de grafos e o algoritmo de Dijkstra para calcular
a rota de menor latência entre bases terrestres e satélites.

1. DEFINIÇÃO DO PROBLEMA:
O problema consiste em otimizar o roteamento de pacotes de dados em uma rede de comunicação espacial
composta por estações terrestres e satélites em órbita.

A comunicação direta entre uma estação e outra pode ser impossível devido à curvatura da Terra,
interferências atmosféricas ou limitações de alcance. Portanto, os dados precisam passar de nó em nó,
utilizando bases e satélites até chegar ao destino.

Cada conexão, chamada de aresta no grafo, possui um custo associado à latência, distância ou degradação
do sinal. O objetivo é encontrar o caminho mais rápido e confiável, ou seja, o caminho de menor custo,
utilizando o Algoritmo de Dijkstra.
"""

import heapq
import matplotlib.pyplot as plt
import networkx as nx


class RedeEspacialGrafo:
    """
    Representa a rede de comunicação utilizando uma estrutura de grafo baseada em listas de adjacência.
    """

    def __init__(self):
        # Dicionário principal contendo a lista de adjacência:
        # nó -> [(vizinho, peso)]
        self.grafo = {}

        # Dicionário auxiliar armazenando coordenadas (X, Y) para a plotagem do grafo
        self.posicoes_nos = {}

    def adicionar_no(self, nome, x, y):
        """
        Adiciona um novo nó ao grafo.
        O nó pode representar uma base terrestre ou um satélite.
        """
        if nome not in self.grafo:
            self.grafo[nome] = []
            self.posicoes_nos[nome] = (x, y)

    def adicionar_aresta(self, u, v, peso):
        """
        Cria uma conexão bidirecional entre dois nós com um custo de latência.
        Como a comunicação pode ocorrer nos dois sentidos, o grafo é não-direcionado.
        """
        if u in self.grafo and v in self.grafo:
            self.grafo[u].append((v, peso))
            self.grafo[v].append((u, peso))
        else:
            print(f"[ERRO] Não foi possível conectar {u} e {v}. Um dos nós não existe.")

    def contar_informacoes(self):
        """
        Conta nós, conexões e informações estruturais do grafo.
        """
        total_nos = len(self.grafo)
        total_conexoes = sum(len(vizinhos) for vizinhos in self.grafo.values())
        total_informacoes = total_nos + total_conexoes

        return total_nos, total_conexoes, total_informacoes

    def listar_estrutura(self):
        """
        Exibe a estrutura completa do grafo no terminal.
        """
        total_nos, total_conexoes, total_informacoes = self.contar_informacoes()

        print("\n" + "=" * 60)
        print("ESTRUTURA DO GRAFO - SPACE CONNECT")
        print("=" * 60)

        print(f"Total de nós: {total_nos}")
        print(f"Total de conexões registradas: {total_conexoes}")
        print(f"Total de informações estruturais: {total_informacoes}")

        if total_informacoes > 30:
            print("Status: requisito de mais de 30 informações ATENDIDO.")
        else:
            print("Status: requisito de mais de 30 informações NÃO ATENDIDO.")

        print("\n--- NÓS CADASTRADOS ---")
        for no in self.grafo:
            print(f"- {no}")

        print("\n--- CONEXÕES DO GRAFO ---")
        for origem, vizinhos in self.grafo.items():
            for destino, peso in vizinhos:
                print(f"{origem:15} -> {destino:15} | Custo/Latência: {peso} ms")

        print("=" * 60)

    def dijkstra(self, origem, destino):
        """
        Calcula o caminho de menor custo entre o nó de origem e o nó de destino
        utilizando o algoritmo de Dijkstra com fila de prioridade.
        """

        distancias = {no: float("inf") for no in self.grafo}
        distancias[origem] = 0

        predecessores = {no: None for no in self.grafo}

        fila_prioridade = [(0, origem)]

        while fila_prioridade:
            distancia_atual, no_atual = heapq.heappop(fila_prioridade)

            if no_atual == destino:
                break

            if distancia_atual > distancias[no_atual]:
                continue

            for vizinho, peso in self.grafo[no_atual]:
                distancia_total = distancia_atual + peso

                if distancia_total < distancias[vizinho]:
                    distancias[vizinho] = distancia_total
                    predecessores[vizinho] = no_atual
                    heapq.heappush(fila_prioridade, (distancia_total, vizinho))

        if distancias[destino] == float("inf"):
            return None, float("inf")

        caminho = []
        no_passo = destino

        while no_passo is not None:
            caminho.insert(0, no_passo)
            no_passo = predecessores[no_passo]

        return caminho, distancias[destino]

    def plotar_grafo(self, caminho_otimo=None):
        """
        Renderiza graficamente a topologia da rede.
        Se um caminho ótimo for fornecido, destaca a rota em vermelho.
        """

        G = nx.Graph()

        for no, vizinhos in self.grafo.items():
            G.add_node(no, pos=self.posicoes_nos[no])

            for vizinho, peso in vizinhos:
                G.add_edge(no, vizinho, weight=peso)

        pos = nx.get_node_attributes(G, "pos")

        plt.figure(figsize=(15, 9))

        nx.draw_networkx_nodes(
            G,
            pos,
            node_size=700,
            node_color="skyblue",
            edgecolors="black"
        )

        nx.draw_networkx_edges(
            G,
            pos,
            width=1,
            edge_color="gray",
            style="solid"
        )

        nx.draw_networkx_labels(
            G,
            pos,
            font_size=8,
            font_weight="bold"
        )

        labels_arestas = nx.get_edge_attributes(G, "weight")

        nx.draw_networkx_edge_labels(
            G,
            pos,
            edge_labels=labels_arestas,
            font_size=8
        )

        if caminho_otimo:
            arestas_caminho = []

            for i in range(len(caminho_otimo) - 1):
                arestas_caminho.append((caminho_otimo[i], caminho_otimo[i + 1]))

            nx.draw_networkx_nodes(
                G,
                pos,
                nodelist=caminho_otimo,
                node_size=800,
                node_color="salmon",
                edgecolors="red"
            )

            nx.draw_networkx_edges(
                G,
                pos,
                edgelist=arestas_caminho,
                width=3,
                edge_color="red",
                style="solid"
            )

        plt.title(
            "SPACE CONNECT - Infraestrutura de Rede Espacial com Grafos",
            fontsize=14,
            fontweight="bold"
        )

        plt.grid(True, linestyle="--", alpha=0.5)
        plt.xlabel("Coordenada Global X")
        plt.ylabel("Coordenada Global Y")

        plt.savefig("grafo_space_connect.png", dpi=300, bbox_inches="tight")
        plt.show()

        print("\n[SUCESSO] Gráfico salvo como: grafo_space_connect.png")


def inicializar_infraestrutura(sistema):
    """
    Popula a rede espacial com nós e arestas.
    A estrutura possui mais de 30 informações considerando nós e conexões registradas.
    """

    # Cadastro dos nós: estações terrestres
    sistema.adicionar_no("Base_Amazonia", 10, 20)
    sistema.adicionar_no("Base_SaoPaulo", 20, 10)
    sistema.adicionar_no("Base_NovaYork", 35, 75)
    sistema.adicionar_no("Base_Lisboa", 80, 75)
    sistema.adicionar_no("Base_Toquio", 150, 20)

    # Cadastro dos nós: satélites
    sistema.adicionar_no("Sat_Alpha", 30, 45)
    sistema.adicionar_no("Sat_Beta", 55, 30)
    sistema.adicionar_no("Sat_Gamma", 70, 60)
    sistema.adicionar_no("Sat_Theta", 55, 80)
    sistema.adicionar_no("Sat_Delta", 95, 40)
    sistema.adicionar_no("Sat_Epsilon", 110, 70)
    sistema.adicionar_no("Sat_Zeta", 130, 35)
    sistema.adicionar_no("Sat_Eta", 140, 65)

    # Definição das conexões e seus respectivos custos
    sistema.adicionar_aresta("Base_Amazonia", "Sat_Alpha", 15)
    sistema.adicionar_aresta("Base_Amazonia", "Sat_Beta", 22)

    sistema.adicionar_aresta("Base_SaoPaulo", "Sat_Alpha", 18)
    sistema.adicionar_aresta("Base_SaoPaulo", "Sat_Beta", 12)

    sistema.adicionar_aresta("Base_NovaYork", "Sat_Theta", 10)
    sistema.adicionar_aresta("Base_NovaYork", "Sat_Gamma", 28)

    sistema.adicionar_aresta("Sat_Alpha", "Sat_Beta", 8)
    sistema.adicionar_aresta("Sat_Alpha", "Sat_Gamma", 25)
    sistema.adicionar_aresta("Sat_Alpha", "Sat_Theta", 30)

    sistema.adicionar_aresta("Sat_Beta", "Sat_Gamma", 14)
    sistema.adicionar_aresta("Sat_Beta", "Sat_Delta", 20)

    sistema.adicionar_aresta("Sat_Theta", "Sat_Gamma", 12)
    sistema.adicionar_aresta("Sat_Theta", "Base_Lisboa", 22)

    sistema.adicionar_aresta("Sat_Gamma", "Base_Lisboa", 10)
    sistema.adicionar_aresta("Sat_Gamma", "Sat_Delta", 15)
    sistema.adicionar_aresta("Sat_Gamma", "Sat_Epsilon", 18)

    sistema.adicionar_aresta("Sat_Delta", "Sat_Epsilon", 12)
    sistema.adicionar_aresta("Sat_Delta", "Sat_Zeta", 22)

    sistema.adicionar_aresta("Base_Lisboa", "Sat_Epsilon", 8)

    sistema.adicionar_aresta("Sat_Epsilon", "Sat_Eta", 14)
    sistema.adicionar_aresta("Sat_Epsilon", "Sat_Zeta", 16)

    sistema.adicionar_aresta("Sat_Zeta", "Sat_Eta", 9)
    sistema.adicionar_aresta("Sat_Zeta", "Base_Toquio", 15)

    sistema.adicionar_aresta("Sat_Eta", "Base_Toquio", 11)


def mostrar_menu():
    print("\n" + "=" * 50)
    print("        SPACE CONNECT - GLOBAL SOLUTION")
    print("=" * 50)
    print("[1] Visualizar mapa completo da rede")
    print("[2] Otimizar roteamento de dados com Dijkstra")
    print("[3] Listar estrutura do grafo")
    print("[0] Encerrar sistema")
    print("=" * 50)


def main():
    rede = RedeEspacialGrafo()
    inicializar_infraestrutura(rede)

    while True:
        mostrar_menu()

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            print("\n[SISTEMA] Renderizando a topologia da rede...")
            rede.plotar_grafo()

        elif opcao == "2":
            print("\n--- NÓS DISPONÍVEIS NA REDE ---")
            print(", ".join(rede.grafo.keys()))
            print("-" * 50)

            origem = input("Digite o nó de ORIGEM dos dados: ").strip()
            destino = input("Digite o nó de DESTINO dos dados: ").strip()

            if origem in rede.grafo and destino in rede.grafo:
                caminho, custo = rede.dijkstra(origem, destino)

                if caminho:
                    print("\n" + "*" * 50)
                    print("        SOLUÇÃO OTIMIZADA ENCONTRADA!")
                    print(f"Rota recomendada: {' -> '.join(caminho)}")
                    print(f"Latência total acumulada: {custo} ms")
                    print("*" * 50)

                    print("\n[SISTEMA] Plotando mapa com a rota destacada...")
                    rede.plotar_grafo(caminho_otimo=caminho)
                else:
                    print(
                        f"\n[ERRO] Não foi possível encontrar uma rota entre {origem} e {destino}."
                    )
            else:
                print(
                    "\n[ERRO] Origem ou destino inválidos. Digite exatamente como aparece na lista."
                )

        elif opcao == "3":
            rede.listar_estrutura()

        elif opcao == "0":
            print("\nSistema finalizado.")
            break

        else:
            print("\n[AVISO] Opção inválida! Tente novamente.")

        input("\nPressione ENTER para voltar ao menu...")


if __name__ == "__main__":
    main()