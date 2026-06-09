"""
Módulo de Pilha (Stack) — estrutura LIFO.
Utilizado para: histórico de consultas do usuário.
"""


class NoPilha:
    def __init__(self, valor):
        self.valor = valor
        self.proximo = None


class Pilha:
    """
    Pilha implementada com nós encadeados (LIFO).
    """

    def __init__(self):
        self._topo = None
        self._tamanho = 0

    def push(self, valor):
        """Empilha um novo valor no topo."""
        no = NoPilha(valor)
        no.proximo = self._topo
        self._topo = no
        self._tamanho += 1

    def pop(self):
        """Remove e retorna o topo. Lança exceção se vazia."""
        if self.esta_vazia():
            raise IndexError("Pilha vazia — não é possível desempilhar.")
        valor = self._topo.valor
        self._topo = self._topo.proximo
        self._tamanho -= 1
        return valor

    def peek(self):
        """Retorna o topo sem remover."""
        if self.esta_vazia():
            return None
        return self._topo.valor

    def esta_vazia(self):
        return self._topo is None

    def tamanho(self):
        return self._tamanho

    def exibir(self):
        """Imprime todos os itens da pilha (topo → base)."""
        if self.esta_vazia():
            print("  [Pilha vazia]")
            return
        atual = self._topo
        pos = 1
        while atual:
            prefixo = "  → (topo)" if pos == 1 else f"  {pos}."
            print(f"{prefixo} {atual.valor}")
            atual = atual.proximo
            pos += 1
        print(f"\n  Total de consultas registradas: {self._tamanho}")
