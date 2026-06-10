# 🛰️ Space Connect - Global Solution

**Disciplina:** Computational Thinking using AI / Dynamic Programming

Este repositório contém a documentação e a implementação do projeto **Space Connect**, focado na otimização de roteamento de pacotes de dados em uma rede de comunicação espacial utilizando teoria dos grafos e algoritmos de caminho mínimo.

## 👥 Integrantes do Grupo

* **Caio Berardo de Araújo** – RM: 560357
* **Giovanni Romano Provazi** – RM: 560434
* **Guilherme Augusto Caseiro** – RM: 559765
* **Leonardo Fernandes Mesquita** – RM: 559623
* **Vitor de Lima Domingues** – RM: 561008

---

## 📖 Definição do Problema

O projeto resolve o problema de **roteamento otimizado de pacotes de dados** entre estações terrestres e satélites em órbita baixa. A comunicação direta entre dois pontos distantes na Terra pode ser inviabilizada pela curvatura do planeta ou por interferências atmosféricas. Logo, os dados devem transitar por nós intermediários (outras bases e satélites).

Cada conexão (aresta) possui um custo logístico, representado pela latência em milissegundos. A solução utiliza o algoritmo de **Dijkstra** para traçar a rota de comunicação mais rápida e confiável.

---

## 🏗️ Arquitetura e Estruturas de Dados

O sistema foi modelado utilizando Programação Orientada a Objetos (POO) em Python, focado em alta eficiência algorítmica:

* **Grafo via Listas de Adjacência:** A topologia da rede é mantida em um dicionário (`self.grafo`), onde cada chave é um nó que aponta para os vizinhos conectados e seus respectivos custos de latência.
* **Min-Heap (Fila de Prioridade):** Utilizada no algoritmo de Dijkstra por meio da biblioteca nativa `heapq`, garantindo a extração constante do nó de menor custo em complexidade logarítmica.
* **Validação Estrutural (> 30 informações):** O sistema possui um método de auditoria interna (`contar_informacoes` e `listar_estrutura`) que contabiliza dinamicamente todas as entidades cadastradas, atestando visualmente no terminal o cumprimento do requisito acadêmico (presença de mais de 30 informações estruturais registradas).

---

## 🚀 Funcionalidades do Sistema

A interface de linha de comando (CLI) centraliza a operação do sistema através de um menu interativo principal:

* **[1] Visualizar mapa completo da rede:** Renderiza a malha total parametrizada. O sistema exibe um gráfico interativo utilizando `NetworkX` e `Matplotlib` e salva automaticamente uma cópia em alta resolução no arquivo local `grafo_space_connect.png`.
* **[2] Otimizar roteamento de dados com Dijkstra:** Solicita a entrada dos nós de origem e destino. O sistema calcula o caminho mínimo de ponta a ponta, informa o custo total de latência acumulada no terminal e plota o mapa destacando exclusivamente a rota exata de transmissão em vermelho.
* **[3] Listar estrutura do grafo:** Executa uma varredura completa na rede, listando detalhadamente todas as bases, satélites, conexões e seus respectivos custos isolados, além de emitir um status validando se o volume de dados da estrutura atingiu a meta estipulada.
* **[0] Encerrar sistema:** Finaliza o loop de execução e a aplicação de forma segura.

---

## ⚙️ Pré-requisitos e Execução

O projeto exige o interpretador **Python 3.8+**.

### 1. Instalação de Dependências
Para a renderização e manipulação visual do grafo, instale as bibliotecas externas necessárias executando o comando abaixo em seu terminal:

```bash
pip install networkx matplotlib