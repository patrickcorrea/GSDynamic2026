"""
Sistema de Análise de Meteoritos - NASA Meteorite Landings
Disciplina: Estruturas de Dados
"""

import os
import sys
from modules import dados, pilha, fila, lista_ligada, busca, ordenacao, relatorio, logger

BANNER = """
======================================================
        SISTEMA DE ANÁLISE DE METEORITOS - NASA
           Padrões Geográficos e Estatísticas
======================================================
"""

MENU = """
                   MENU PRINCIPAL                
===================================================
1. Carregar / Atualizar dados da NASA
2. Listar meteoritos (Lista Ligada)
3. Buscar meteorito por nome
4. Buscar meteorito por ID
5. Ordenar por massa (vários algoritmos)
6. Ordenar por ano
7. Fila de processamento (top mais pesados)
8. Pilha – histórico de consultas
9. Análise geográfica por continente
10. Relatório completo
0. Sair
"""


def main():
    print(BANNER)
    log = logger.Logger("logs/sistema.log")
    log.info("Sistema iniciado")

    meteoritos = []
    lista = lista_ligada.ListaDuplamenteLigada()
    historico = pilha.Pilha()
    fila_proc = fila.Fila()

    while True:
        print(MENU)
        try:
            opcao = input("Escolha uma opção: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nEncerrando sistema...")
            break

        if opcao == "1":
            print("\nCarregando dados da NASA...")
            meteoritos = dados.carregar_dados()
            if meteoritos:
                lista = lista_ligada.ListaDuplamenteLigada()
                for m in meteoritos:
                    lista.inserir(m)
                print(f"{len(meteoritos)} meteoritos carregados com sucesso!")
                log.info(f"{len(meteoritos)} meteoritos carregados")
            else:
                print("Falha ao carregar dados.")

        elif opcao == "2":
            if not meteoritos:
                print("Carregue os dados primeiro (opção 1).")
                continue
            limite = input("Quantos deseja listar? (Enter = 20): ").strip()
            limite = int(limite) if limite.isdigit() else 20
            print(f"\n{'ID':<8} {'Nome':<35} {'Massa (g)':<14} {'Ano':<6} {'Localização'}")
            print("─" * 90)
            lista.percorrer(limite)
            historico.push(f"Listagem de {limite} meteoritos")
            log.info(f"Listagem de {limite} registros")

        elif opcao == "3":
            if not meteoritos:
                print("Carregue os dados primeiro (opção 1).")
                continue
            nome = input("Nome do meteorito: ").strip()
            resultado = busca.busca_linear_nome(meteoritos, nome)
            if resultado:
                print(f"\n Encontrado:")
                dados.exibir_meteorito(resultado)
            else:
                print(f" Meteorito '{nome}' não encontrado.")
            historico.push(f"Busca por nome: '{nome}'")
            log.info(f"Busca linear por nome: {nome}")

        elif opcao == "4":
            if not meteoritos:
                print(" Carregue os dados primeiro (opção 1).")
                continue
            id_str = input("ID do meteorito: ").strip()
            if not id_str.isdigit():
                print("ID inválido.")
                continue
            ordenados_id = ordenacao.merge_sort(meteoritos, chave="id")
            resultado = busca.busca_binaria_id(ordenados_id, int(id_str))
            if resultado:
                print(f"\nEncontrado via Busca Binária:")
                dados.exibir_meteorito(resultado)
            else:
                print(f"ID {id_str} não encontrado.")
            historico.push(f"Busca binária por ID: {id_str}")
            log.info(f"Busca binária por ID: {id_str}")

        elif opcao == "5":
            if not meteoritos:
                print("Carregue os dados primeiro (opção 1).")
                continue
            print("\nEscolha o algoritmo de ordenação:")
            print("  1. Bubble Sort")
            print("  2. Selection Sort")
            print("  3. Insertion Sort")
            print("  4. Merge Sort")
            print("  5. Quick Sort")
            alg = input("Opção: ").strip()
            algs = {
                "1": ("Bubble Sort",    ordenacao.bubble_sort),
                "2": ("Selection Sort", ordenacao.selection_sort),
                "3": ("Insertion Sort", ordenacao.insertion_sort),
                "4": ("Merge Sort",     ordenacao.merge_sort),
                "5": ("Quick Sort",     ordenacao.quick_sort),
            }
            if alg not in algs:
                print("Opção inválida.")
                continue
            nome_alg, func = algs[alg]
            import time
            inicio = time.time()
            ordenados = func(meteoritos, chave="mass")
            fim = time.time()
            print(f"\nOrdenado por massa com {nome_alg} em {fim-inicio:.4f}s")
            print(f"\n{'#':<5} {'Nome':<35} {'Massa (g)':<14} {'Ano'}")
            print("─" * 65)
            for i, m in enumerate(ordenados[-20:][::-1], 1):
                massa = f"{m.get('mass','?'):,.1f}" if m.get('mass') else "?"
                ano   = m.get('year', '?')
                print(f"{i:<5} {m.get('name','?'):<35} {massa:<14} {ano}")
            historico.push(f"Ordenação por massa: {nome_alg}")
            log.info(f"Ordenação por massa com {nome_alg}")

        elif opcao == "6":
            if not meteoritos:
                print("Carregue os dados primeiro (opção 1).")
                continue
            ordenados = ordenacao.merge_sort(meteoritos, chave="year")
            print(f"\nOrdenado por ano (Merge Sort)")
            print(f"\n{'#':<5} {'Nome':<35} {'Ano':<8} {'Massa (g)'}")
            print("─" * 65)
            for i, m in enumerate(ordenados[:20], 1):
                massa = f"{m.get('mass','?'):,.1f}" if m.get('mass') else "?"
                ano   = m.get('year', '?')
                print(f"{i:<5} {m.get('name','?'):<35} {str(ano):<8} {massa}")
            historico.push("Ordenação por ano")
            log.info("Ordenação por ano com Merge Sort")

        elif opcao == "7":
            if not meteoritos:
                print("Carregue os dados primeiro (opção 1).")
                continue
            n_str = input("Quantos meteoritos enfileirar? (Enter = 10): ").strip()
            n = int(n_str) if n_str.isdigit() else 10
            ordenados = ordenacao.quick_sort(meteoritos, chave="mass")
            top = [m for m in ordenados if m.get("mass")][-n:][::-1]
            fila_proc = fila.Fila()
            for m in top:
                fila_proc.enqueue(m)
            print(f"\n{fila_proc.tamanho()} meteoritos na fila de processamento:")
            print(f"\n{'Pos':<5} {'Nome':<35} {'Massa (g)'}")
            print("─" * 60)
            pos = 1
            fila_temp = fila.Fila()
            while not fila_proc.esta_vazia():
                m = fila_proc.dequeue()
                massa = f"{m.get('mass'):,.1f}"
                print(f"{pos:<5} {m.get('name','?'):<35} {massa}")
                fila_temp.enqueue(m)
                pos += 1
            historico.push(f"Fila de processamento: top {n}")
            log.info(f"Fila de processamento com {n} meteoritos")

        elif opcao == "8":
            print("\nHistórico de consultas (Pilha - LIFO):")
            print("─" * 40)
            historico.exibir()
            log.info("Exibição do histórico")

        elif opcao == "9":
            if not meteoritos:
                print("Carregue os dados primeiro (opção 1).")
                continue
            relatorio.analise_geografica(meteoritos)
            historico.push("Análise geográfica")
            log.info("Análise geográfica executada")

        elif opcao == "10":
            if not meteoritos:
                print("Carregue os dados primeiro (opção 1).")
                continue
            relatorio.relatorio_completo(meteoritos)
            historico.push("Relatório completo gerado")
            log.info("Relatório completo gerado")

        elif opcao == "0":
            print("\nEncerrando sistema. Até logo! ")
            log.info("Sistema encerrado pelo usuário")
            break

        else:
            print("Opção inválida. Tente novamente.")

        input("\nPressione Enter para continuar...")


if __name__ == "__main__":
    main()
