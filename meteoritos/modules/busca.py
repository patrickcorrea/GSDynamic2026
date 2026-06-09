"""
Módulo de Algoritmos de Busca.
  - Busca Linear: por nome (case-insensitive, busca parcial)
  - Busca Binária: por ID (requer lista previamente ordenada por ID)
"""


def busca_linear_nome(meteoritos, nome):
    """
    Busca linear nos meteoritos pelo nome (parcial, case-insensitive).
    Complexidade: O(n)
    Retorna o primeiro meteorito encontrado ou None.
    """
    nome_lower = nome.lower().strip()
    for m in meteoritos:
        if nome_lower in m.get("name", "").lower():
            return m
    return None


def busca_binaria_id(meteoritos_ordenados, id_alvo):
    """
    Busca binária em lista ordenada por ID.
    Complexidade: O(log n)
    Retorna o meteorito encontrado ou None.
    """
    esquerda = 0
    direita = len(meteoritos_ordenados) - 1

    while esquerda <= direita:
        meio = (esquerda + direita) // 2
        id_meio = meteoritos_ordenados[meio].get("id", -1)

        if id_meio == id_alvo:
            return meteoritos_ordenados[meio]
        elif id_meio < id_alvo:
            esquerda = meio + 1
        else:
            direita = meio - 1

    return None


def busca_linear_todos(meteoritos, nome):
    """
    Busca linear que retorna TODOS os meteoritos com o nome parcialmente correspondente.
    """
    nome_lower = nome.lower().strip()
    return [m for m in meteoritos if nome_lower in m.get("name", "").lower()]
