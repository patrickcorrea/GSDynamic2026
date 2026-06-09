# Sistema de Analise de Meteoritos - NASA Meteorite Landings

Projeto desenvolvido para a disciplina de Estruturas de Dados da turma 2ESR.
O sistema coleta, organiza e analisa dados reais de quedas de meteoritos ao redor do mundo, utilizando a base publica da NASA.

---

## Descricao do Projeto

Aplicacao em Python que permite buscar, ordenar e analisar registros de meteoritos. O sistema roda no terminal e utiliza estruturas de dados e algoritmos implementados do zero.

---

## Objetivo da Solucao

Demonstrar na pratica o uso de estruturas de dados e algoritmos estudados em aula, aplicados a um problema real de analise de dados espaciais.

---

## Tema Escolhido

Meteoritos e Padroes Geograficos

---

## Fonte dos Dados

NASA Open Data Portal - Meteorite Landings
API: https://data.nasa.gov/resource/gh4g-9sfh.json
Os dados sao de dominio publico e incluem mais de 45.000 registros com nome, massa, classe, ano de queda e coordenadas geograficas.

---

## Estruturas de Dados Implementadas

Pilha (modules/pilha.py) - utilizada para armazenar o historico de consultas do usuario (LIFO)

Fila (modules/fila.py) - utilizada para a fila de processamento dos meteoritos mais pesados (FIFO)

Lista Duplamente Ligada (modules/lista_ligada.py) - utilizada para o armazenamento principal dos meteoritos em memoria

---

## Algoritmos Utilizados

Busca Linear - busca por nome, percorre todos os registros um a um

Busca Binaria - busca por ID em lista ordenada, divide a lista ao meio a cada passo

Bubble Sort - ordenacao por massa

Selection Sort - ordenacao por massa

Insertion Sort - ordenacao por massa

Merge Sort - ordenacao por ano e por massa

Quick Sort - utilizado na fila dos mais pesados

---

## Tecnologias e Bibliotecas Utilizadas

Python 3.8 ou superior
urllib - conexao com a API da NASA (biblioteca padrao)
json - cache local dos dados (biblioteca padrao)
csv - leitura e escrita de arquivos (biblioteca padrao)
collections - analise estatistica (biblioteca padrao)

Nenhuma biblioteca externa e necessaria. O projeto roda com Python padrao.

---

## Funcionamento

main.py - menu principal e ponto de entrada do sistema
modules/dados.py - carregamento dos dados via API, CSV ou cache JSON
modules/pilha.py - estrutura de pilha
modules/fila.py - estrutura de fila
modules/lista_ligada.py - lista duplamente ligada
modules/busca.py - algoritmos de busca
modules/ordenacao.py - algoritmos de ordenacao
modules/relatorio.py - analise geografica e relatorio estatistico
modules/logger.py - registro de logs de execucao
data/ - arquivos de dados gerados pelo sistema
logs/ - logs de execucao

---

## Instrucoes de Execucao

1. Extraia os arquivos do projeto
2. Abra a pasta no PyCharm ou em qualquer editor Python
3. Execute o arquivo main.py
4. No menu, selecione a opcao 1 para carregar os dados da NASA
5. Utilize as demais opcoes para buscar, ordenar e analisar os meteoritos

Requisito: Python 3.8 ou superior. Nenhuma instalacao adicional necessaria.

---

## Integrantes

Patrick Correa Haddad - RM 564088
Joao Pedro Menezes - RM 566070

Turma: 2ESR
