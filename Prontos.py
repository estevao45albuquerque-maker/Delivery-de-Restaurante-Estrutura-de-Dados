import random
class Pratos:
    def __init__(self,  dado, prox=None, prev=None):
        self.dado = dado
        self.prox = prox
        self.prev = prev

class Prontos:
    def __init__(self):
        self.head = None
        self.tail = None

    def mostrar_lista(self):
        if self.head == None:
            print('Lista VAZIA!')
        else:
            elemento = self.head
            while elemento != None:
                print(elemento.dado)
                elemento = elemento.prox

    def inserir_inicio(self, dado):
        novo = Pratos(dado)
        if self.tail is None: 
            self.head = novo
            self.tail = novo
        else:
            novo.prox = self.head
            self.head.prev = novo
            self.head = novo

    def remover_inicial(self):
        if self.head != None:
            self.head = self.head.prox
            if self.head != None:
                self.head.prev = None
            else:
                self.tail = None

    def inserir_fim(self, dado):
        novo = Pratos(dado)
        if self.tail is None: 
            self.head = novo
            self.tail = novo
        else:
            novo.prev = self.tail
            self.tail.prox = novo
            self.tail = novo

    def remover_fim(self):
        penultimo = None
        if self.tail != None:
            penultimo = self.tail.prev
        if penultimo is None:
            self.tail = None
            self.head = None
        else:
            penultimo.prox = None
            self.tail = penultimo
