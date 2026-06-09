"""
Módulo de Fila (Queue) — estrutura FIFO.
Utilizado para: fila de processamento dos meteoritos mais pesados.
"""


class NoFila:
    def __init__(self, valor):
        self.valor = valor
        self.proximo = None


class Fila:
    """
    Fila implementada com nós encadeados (FIFO).
    """

    def __init__(self):
        self._inicio = None
        self._fim = None
        self._tamanho = 0

    def enqueue(self, valor):
        """Insere um elemento no final da fila."""
        no = NoFila(valor)
        if self._fim:
            self._fim.proximo = no
        self._fim = no
        if self._inicio is None:
            self._inicio = no
        self._tamanho += 1

    def dequeue(self):
        """Remove e retorna o elemento do início da fila."""
        if self.esta_vazia():
            raise IndexError("Fila vazia — não é possível desenfileirar.")
        valor = self._inicio.valor
        self._inicio = self._inicio.proximo
        if self._inicio is None:
            self._fim = None
        self._tamanho -= 1
        return valor

    def frente(self):
        """Retorna o primeiro elemento sem remover."""
        if self.esta_vazia():
            return None
        return self._inicio.valor

    def esta_vazia(self):
        return self._inicio is None

    def tamanho(self):
        return self._tamanho
