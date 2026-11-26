class Entregadores:
    def __init__(self, data, prox=None, prev=None):
        self.data = data
        self.prox = prox
        self.prev = prev

class Entregar:
    def __init__(self):
        self.head = None
        self.tail = None
        self.atual = None

    def mostrar_lista(self):
        atual = self.head
        while True:
            print(atual.data)
            atual = atual.prox
            if atual == self.head:
                break

    def inserir_inicio(self, data):
        novo = Entregadores(data)
        if self.tail is None: 
            self.head = novo
            self.tail = novo
            self.atual = novo
            novo.prox = novo
            novo.prev = novo
        else:
            novo.prox = self.head
            novo.prev = self.tail
            self.head.prev = novo
            self.head = novo
            self.tail.prox = novo

    def remover_inicio(self):
        if self.head is not None:
            if self.head == self.tail:
                self.head = None
                self.tail = None
                self.atual = None
            else:
                removido = self.head
                self.head = self.head.prox
                self.head.prev = self.tail
                self.tail.prox = self.head
                if self.atual == removido:
                    self.atual = self.head

    def inserir_fim(self, data):
        novo = Entregadores(data)
        if self.tail is None: 
            self.head = novo
            self.tail = novo
            self.atual = novo
            novo.prox = novo
            novo.prev = novo
        else:
            novo.prev = self.tail
            novo.prox = self.head
            self.tail.prox = novo
            self.tail = novo
            self.head.prev = novo

    def remover_fim(self):
        penultimo = None
        if self.tail != None:
            penultimo = self.tail.prev
        if penultimo is None:
            self.tail = None
            self.head = None
            self.atual = None
        else:
            removido = self.tail
            penultimo.prox = self.head
            self.tail = penultimo
            self.head.prev = self.tail
            self.atual.prev = self.tail
            if self.atual == removido:
                self.atual = self.head

    def proximo(self):
        if self.head == None:
            return None
        if self.atual == None:
            self.atual = self.head
        else:
            self.atual = self.atual.prox
        return self.atual