import random

class No_cardapio:
    def __init__(self, dado, numero, prox=None):
        self.dado = dado
        self.numero = numero
        self.prox = prox


class Lista_cardapio:
    def __init__(self):
        self.primeiro = None

    def inserir_fim(self, dado, numero):
        novo = No_cardapio(dado, numero)

        if self.primeiro is None:
            self.primeiro = novo

        else:
            atual = self.primeiro
            anterior = None

            while atual is not None and atual.numero < numero:
                anterior = atual
                atual = atual.prox

            if anterior is None:
                novo.prox = self.primeiro
                self.primeiro = novo

            else:
                novo.prox = atual
                anterior.prox = novo

    def sortear(self):
        if self.primeiro is None:
            return None
        quantidade = 0
        atual = self.primeiro
        while atual is not None:
            quantidade += 1
            atual = atual.prox
        numero = random.randint(1, quantidade)
        atual = self.primeiro
        for _ in range(numero - 1):
            atual = atual.prox
    
        return atual.dado, atual.numero