"""
Módulo de Algoritmos de Ordenação.
Implementa: Bubble Sort, Selection Sort, Insertion Sort, Merge Sort, Quick Sort.
Todos recebem uma lista de dicts e uma chave para ordenar.
"""


def _obter_valor(m, chave):
    """Extrai o valor da chave com fallback para -inf (nulos vão para o final)."""
    v = m.get(chave)
    if v is None:
        return float('-inf')
    try:
        return float(v)
    except (TypeError, ValueError):
        return str(v)


def bubble_sort(meteoritos, chave="mass"):
    """
    Bubble Sort — O(n²).
    Compara pares adjacentes e os troca se necessário.
    """
    lst = list(meteoritos)
    n = len(lst)
    for i in range(n):
        trocou = False
        for j in range(0, n - i - 1):
            if _obter_valor(lst[j], chave) > _obter_valor(lst[j + 1], chave):
                lst[j], lst[j + 1] = lst[j + 1], lst[j]
                trocou = True
        if not trocou:
            break
    return lst


def selection_sort(meteoritos, chave="mass"):
    """
    Selection Sort — O(n²).
    Seleciona o menor elemento e o coloca na posição correta.
    """
    lst = list(meteoritos)
    n = len(lst)
    for i in range(n):
        idx_min = i
        for j in range(i + 1, n):
            if _obter_valor(lst[j], chave) < _obter_valor(lst[idx_min], chave):
                idx_min = j
        lst[i], lst[idx_min] = lst[idx_min], lst[i]
    return lst


def insertion_sort(meteoritos, chave="mass"):
    """
    Insertion Sort — O(n²) médio, O(n) melhor caso.
    Insere cada elemento na posição correta.
    """
    lst = list(meteoritos)
    for i in range(1, len(lst)):
        atual = lst[i]
        j = i - 1
        while j >= 0 and _obter_valor(lst[j], chave) > _obter_valor(atual, chave):
            lst[j + 1] = lst[j]
            j -= 1
        lst[j + 1] = atual
    return lst


def merge_sort(meteoritos, chave="mass"):
    """
    Merge Sort — O(n log n).
    Divide e conquista: divide ao meio, ordena cada metade e mescla.
    """
    lst = list(meteoritos)
    if len(lst) <= 1:
        return lst

    meio = len(lst) // 2
    esquerda = merge_sort(lst[:meio], chave)
    direita  = merge_sort(lst[meio:], chave)
    return _mesclar(esquerda, direita, chave)


def _mesclar(esq, dir, chave):
    resultado = []
    i = j = 0
    while i < len(esq) and j < len(dir):
        if _obter_valor(esq[i], chave) <= _obter_valor(dir[j], chave):
            resultado.append(esq[i])
            i += 1
        else:
            resultado.append(dir[j])
            j += 1
    resultado.extend(esq[i:])
    resultado.extend(dir[j:])
    return resultado


def quick_sort(meteoritos, chave="mass"):
    """
    Quick Sort — O(n log n) médio, O(n²) pior caso.
    Seleciona pivô e particiona em menores/maiores.
    """
    lst = list(meteoritos)
    _quick_sort_inplace(lst, 0, len(lst) - 1, chave)
    return lst


def _quick_sort_inplace(lst, baixo, alto, chave):
    if baixo < alto:
        p = _particionar(lst, baixo, alto, chave)
        _quick_sort_inplace(lst, baixo, p - 1, chave)
        _quick_sort_inplace(lst, p + 1, alto, chave)


def _particionar(lst, baixo, alto, chave):
    pivo = _obter_valor(lst[alto], chave)
    i = baixo - 1
    for j in range(baixo, alto):
        if _obter_valor(lst[j], chave) <= pivo:
            i += 1
            lst[i], lst[j] = lst[j], lst[i]
    lst[i + 1], lst[alto] = lst[alto], lst[i + 1]
    return i + 1
