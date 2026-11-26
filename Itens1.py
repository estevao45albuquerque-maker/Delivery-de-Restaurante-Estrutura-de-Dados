
class No:
    def __init__(self, chave, valor, numero):
        self.chave = chave
        self.valor = valor
        self.numero = numero
        self.prox = None
        self.prox_numero = None  # ADICIONADO

class TabelaHash:
    def __init__(self, m=11):
        self.m = m  # posições (primo)
        self.n = 0  # elementos
        self.tabela = [None] * m  # cabeças das listas
        self.tabela_numero = [None] * m  # ADICIONADO

    def _hash(self, chave):
        if isinstance(chave, int):
            return chave % self.m
        h = 0
        for c in str(chave):  # polinomial
            h = (h * 31 + ord(c)) % self.m
        return h

    def inserir(self, chave, valor):
        i = self._hash(chave)
        atual = self.tabela[i]
        while atual is not None:  # já existe?
            if atual.chave == chave:
                atual.valor = valor  # atualiza
                return
            atual = atual.prox

        novo = No(chave, valor, self.n+1)  # insere no início
        novo.prox = self.tabela[i]
        self.tabela[i] = novo

        # ADICIONADO: inserção na tabela pelo número
        j = self._hash(novo.numero)
        novo.prox_numero = self.tabela_numero[j]
        self.tabela_numero[j] = novo

        self.n += 1
        if self.n / self.m > 0.75:  # fator de carga
            self._redimensionar()

    def buscar(self, chave):
        i = self._hash(chave)
        atual = self.tabela[i]
        while atual is not None:
            if atual.chave == chave:
                return atual.valor
            atual = atual.prox
        return None  # não encontrada

    # ADICIONADO: busca pelo número
    def buscar_numero(self, numero):
        j = self._hash(numero)
        atual = self.tabela_numero[j]

        while atual is not None:
            if atual.numero == numero:
                return atual.chave
            atual = atual.prox_numero

        return None

    def remover(self, chave):
        i = self._hash(chave)
        anterior, atual = None, self.tabela[i]

        while atual is not None:
            if atual.chave == chave:

                if anterior is None:  # era a cabeça
                    self.tabela[i] = atual.prox
                else:
                    anterior.prox = atual.prox

                # ADICIONADO: remoção da tabela pelo número
                j = self._hash(atual.numero)
                ant_num, atual_num = None, self.tabela_numero[j]

                while atual_num is not None:
                    if atual_num.numero == atual.numero:
                        if ant_num is None:
                            self.tabela_numero[j] = atual_num.prox_numero
                        else:
                            ant_num.prox_numero = atual_num.prox_numero
                        break
                    ant_num, atual_num = atual_num, atual_num.prox_numero
                self.n -= 1
                return True
            anterior, atual = atual, atual.prox
        return False

    def _redimensionar(self):
        antiga = self.tabela
        self.m = 2 * self.m + 1
        self.tabela = [None] * self.m

        # ADICIONADO: recria a tabela pelo número
        self.tabela_numero = [None] * self.m

        self.n = 0

        for cabeca in antiga:  # reinsere tudo
            atual = cabeca
            while atual is not None:
                self.inserir(atual.chave, atual.valor)
                atual = atual.prox
