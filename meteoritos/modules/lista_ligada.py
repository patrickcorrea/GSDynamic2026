"""
Módulo de Lista Duplamente Ligada.
Utilizado para: armazenamento principal dos meteoritos em memória.
"""


class No:
    def __init__(self, dado):
        self.dado = dado
        self.anterior = None
        self.proximo = None


class ListaDuplamenteLigada:
    """
    Lista duplamente ligada — permite percurso em ambas as direções.
    """

    def __init__(self):
        self._cabeca = None
        self._cauda = None
        self._tamanho = 0

    def inserir(self, dado):
        """Insere um novo nó no final da lista."""
        no = No(dado)
        if self._cauda:
            self._cauda.proximo = no
            no.anterior = self._cauda
        else:
            self._cabeca = no
        self._cauda = no
        self._tamanho += 1

    def inserir_inicio(self, dado):
        """Insere um novo nó no início da lista."""
        no = No(dado)
        if self._cabeca:
            self._cabeca.anterior = no
            no.proximo = self._cabeca
        else:
            self._cauda = no
        self._cabeca = no
        self._tamanho += 1

    def remover(self, nome):
        """Remove o primeiro nó com o nome dado. Retorna True se removido."""
        atual = self._cabeca
        while atual:
            if atual.dado.get("name", "").lower() == nome.lower():
                if atual.anterior:
                    atual.anterior.proximo = atual.proximo
                else:
                    self._cabeca = atual.proximo
                if atual.proximo:
                    atual.proximo.anterior = atual.anterior
                else:
                    self._cauda = atual.anterior
                self._tamanho -= 1
                return True
            atual = atual.proximo
        return False

    def percorrer(self, limite=None):
        """Percorre e imprime os nós da lista."""
        atual = self._cabeca
        cont = 0
        while atual and (limite is None or cont < limite):
            m = atual.dado
            massa = f"{m['mass']:>12,.1f}" if m.get("mass") else f"{'?':>12}"
            ano   = m.get("year", "?")
            lat   = f"{m['reclat']:.2f}"  if m.get("reclat")  else "?"
            lng   = f"{m['reclong']:.2f}" if m.get("reclong") else "?"
            loc   = f"({lat}, {lng})"
            print(f"{m.get('id',0):<8} {m.get('name','?'):<35} {massa} g   {str(ano):<6} {loc}")
            atual = atual.proximo
            cont += 1
        print(f"\n  Exibindo {cont} de {self._tamanho} meteoritos.")

    def percorrer_reverso(self, limite=None):
        """Percorre e imprime os nós da lista em ordem reversa."""
        atual = self._cauda
        cont = 0
        while atual and (limite is None or cont < limite):
            m = atual.dado
            print(f"  {m.get('name','?')} — {m.get('year','?')}")
            atual = atual.anterior
            cont += 1

    def tamanho(self):
        return self._tamanho

    def esta_vazia(self):
        return self._cabeca is None
